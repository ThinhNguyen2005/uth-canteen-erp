import hashlib
import json
import math
from secrets import token_urlsafe
from uuid import UUID

from psycopg2.errors import UniqueViolation

from odoo import _, api, Command, fields, models
from odoo.exceptions import AccessError, ConcurrencyError, UserError, ValidationError


class PosOrder(models.Model):
    _inherit = "pos.order"

    service_state = fields.Selection([
        ("received", "Received"), ("preparing", "Preparing"), ("ready", "Ready"),
        ("completed", "Completed"), ("cancelled", "Cancelled"),
    ], index=True, copy=False)
    fulfillment_type = fields.Selection([("dine_in", "Dine-in"), ("takeaway", "Takeaway")], copy=False)
    canteen_request_key = fields.Char(copy=False, groups="base.group_system")
    canteen_request_hash = fields.Char(copy=False, groups="base.group_system")
    canteen_tracking_token = fields.Char(copy=False, groups="base.group_system")
    _unique_canteen_key = models.Constraint("UNIQUE(canteen_request_key)", "Order request already exists.")
    _unique_canteen_tracking = models.Constraint("UNIQUE(canteen_tracking_token)", "Order tracking token already exists.")

    _CANTEEN_SYSTEM_FIELDS = {"canteen_request_key", "canteen_request_hash", "canteen_tracking_token"}
    _CANTEEN_PROTECTED = {"service_state", "fulfillment_type"} | _CANTEEN_SYSTEM_FIELDS

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            cleaned_vals_list = []
            for vals in vals_list:
                touched = self._CANTEEN_PROTECTED.intersection(vals)
                if touched:
                    if any(vals[field] is not False and vals[field] is not None for field in touched):
                        raise AccessError(_("Use the canteen order workflow."))
                    vals = {k: v for k, v in vals.items() if k not in touched}
                cleaned_vals_list.append(vals)
            vals_list = cleaned_vals_list
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su:
            touched = self._CANTEEN_PROTECTED.intersection(vals)
            if touched:
                self.check_access("write")
                unreadable = touched & self._CANTEEN_SYSTEM_FIELDS
                if unreadable and not self.env.user.has_group("base.group_system"):
                    if any(vals[field] is not False and vals[field] is not None for field in unreadable):
                        raise AccessError(_("Use the canteen order workflow."))
                else:
                    unreadable = set()
                for field in touched - unreadable:
                    new_val = False if vals[field] is None else vals[field]
                    if new_val is not False and not isinstance(new_val, str):
                        raise AccessError(_("Use the canteen order workflow."))
                    if any((order[field] or False) != new_val for order in self):
                        raise AccessError(_("Use the canteen order workflow."))
                vals = {k: v for k, v in vals.items() if k not in touched}
        result = super().write(vals)
        if vals.get("state") == "cancel":
            self.filtered(lambda o: o.service_state and o.service_state != "completed").sudo().write(
                {"service_state": "cancelled"}
            )
        return result

    def _send_order(self):
        result = super()._send_order()
        if self.state == "paid" and self.config_id.canteen_qr_enabled and not self.service_state and not self.is_refund:
            self.sudo().write({
                "service_state": "received",
                "fulfillment_type": "dine_in" if self.table_id else "takeaway",
            })
        return result

    @api.model
    def _canteen_location(self, token):
        if not isinstance(token, str) or len(token) != 32:
            raise ValidationError(_("Invalid canteen QR."))
        table = self.env["restaurant.table"].sudo().search([
            ("qr_token", "=", token), ("active", "=", True), ("floor_id.active", "=", True),
        ], limit=1)
        configs = self.env["pos.config"].sudo()
        if table:
            configs = table.floor_id.pos_config_ids.filtered(lambda config: config.active and config.canteen_qr_enabled)
        else:
            configs = configs.search([("takeaway_qr_token", "=", token), ("canteen_qr_enabled", "=", True)])
        if not configs:
            raise ValidationError(_("Invalid or inactive canteen QR."))
        sessions = configs.current_session_id.filtered(lambda session: session.state == "opened")
        if len(sessions) != 1:
            raise UserError(_("A single serving POS session must be open for this QR."))
        return sessions, table

    @api.model
    def _canteen_products(self, config):
        return self.env["product.product"].sudo().with_company(config.company_id).search([
            ("canteen_published", "=", True), ("available_in_pos", "=", True), ("sale_ok", "=", True),
            ("company_id", "in", [False, config.company_id.id]),
            ("type", "!=", "combo"),
        ], order="name, id")

    @api.model
    def _canteen_unit_price(self, product, config, qty=1):
        pricelist = config.pricelist_id
        price = (pricelist._get_product_price(product, qty, currency=config.currency_id)
                 if pricelist else product.currency_id._convert(
                     product.lst_price, config.currency_id, config.company_id, fields.Date.context_today(product),
                 ))
        return config.currency_id.round(price)

    @api.model
    def _canteen_validate_cart(self, lines):
        if not isinstance(lines, list) or not 1 <= len(lines) <= 30:
            raise ValidationError(_("Select between 1 and 30 different products."))
        normalized = {}
        for line in lines:
            if not isinstance(line, dict):
                raise ValidationError(_("Invalid order line."))
            product_id = line.get("product_id")
            qty = line.get("qty")
            price = line.get("expected_price_unit")
            note = line.get("customer_note", "")
            if (type(product_id) is not int or not 0 < product_id < 2**31 or product_id in normalized
                    or type(qty) is not int or not 1 <= qty <= 20
                    or type(price) not in (float, int) or not 0 <= price <= 10**9 or not math.isfinite(price)
                    or not isinstance(note, str) or len(note) > 200):
                raise ValidationError(_("Invalid product, quantity, price or note."))
            normalized[product_id] = (qty, float(price), note.strip())
        return sorted(normalized.items())

    @api.model
    def _canteen_submit(self, token, key, lines):
        try:
            parsed = UUID(key)
        except (ValueError, AttributeError, TypeError):
            raise ValidationError(_("Invalid order request key.")) from None
        if parsed.version != 4 or not isinstance(token, str) or len(token) != 32:
            raise ValidationError(_("Invalid order request."))
        key = str(parsed)
        cart = self._canteen_validate_cart(lines)
        digest = hashlib.sha256(json.dumps([token, cart], ensure_ascii=False).encode()).hexdigest()
        orders = self.sudo()
        existing = orders.search([("canteen_request_key", "=", key)], limit=1)
        if existing:
            if existing.canteen_request_hash != digest:
                raise UserError(_("This request key belongs to a different order."))
            return existing, False

        session, table = self._canteen_location(token)
        session.lock_for_update(allow_referencing=True)
        config = session.config_id
        catalog = {product.id: product for product in self._canteen_products(config)}
        products = self.env["product.template"].sudo().browse(sorted({
            catalog[product_id].product_tmpl_id.id for product_id, _payload in cart if product_id in catalog
        }))
        products.lock_for_update(allow_referencing=True)
        order_lines = []
        total = untaxed = 0
        for product_id, (qty, expected, note) in cart:
            product = catalog.get(product_id)
            if not product or product.canteen_is_out_of_stock:
                raise UserError(_("Product %(product)s is unavailable.", product=product.display_name if product else product_id))
            price = self._canteen_unit_price(product, config, qty)
            if config.currency_id.compare_amounts(price, expected):
                raise UserError(_("The price of %(product)s has changed to %(price)s.", product=product.display_name, price=price))
            taxes = product.taxes_id.filtered_domain(self.env["account.tax"]._check_company_domain(config.company_id))
            mapped = config.default_fiscal_position_id.map_tax(taxes)
            unit_price = self.env["account.tax"]._fix_tax_included_price_company(price, taxes, mapped, config.company_id)
            amounts = mapped.compute_all(unit_price, config.currency_id, qty, product=product)
            total += amounts["total_included"]
            untaxed += amounts["total_excluded"]
            order_lines.append(Command.create({
                "product_id": product.id, "qty": qty, "price_unit": unit_price,
                "tax_ids": [Command.set(taxes.ids)], "price_subtotal": amounts["total_excluded"],
                "price_subtotal_incl": amounts["total_included"], "customer_note": note,
            }))
        try:
            with self.env.cr.savepoint():
                order = orders.with_company(config.company_id).create({
                    "session_id": session.id, "user_id": session.user_id.id,
                    "state": "draft", "service_state": "received",
                    "fulfillment_type": "dine_in" if table else "takeaway", "table_id": table.id,
                    "canteen_request_key": key, "canteen_request_hash": digest,
                    "canteen_tracking_token": token_urlsafe(24),
                    "amount_total": total, "amount_tax": total - untaxed, "amount_paid": 0,
                    "amount_return": 0, "lines": order_lines,
                })
        except UniqueViolation as error:
            if not error.diag.constraint_name.endswith("unique_canteen_key"):
                raise
            raise ConcurrencyError() from error
        config.notify_synchronisation(session.id, 0, {
            "pos.order": order.ids, "pos.order.line": order.lines.ids,
        })
        return order, True
