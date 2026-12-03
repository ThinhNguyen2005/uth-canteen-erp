from secrets import token_urlsafe

from odoo import _, fields, models
from odoo.exceptions import AccessError


class ProductTemplate(models.Model):
    _inherit = "product.template"

    canteen_published = fields.Boolean(string="Visible on canteen menu", index=True)
    canteen_is_out_of_stock = fields.Boolean(string="Temporarily sold out")
    canteen_category = fields.Selection(
        [("rice", "Rice"), ("noodle", "Noodles"), ("drink", "Drinks"),
         ("snack", "Snacks"), ("fastfood", "Fast food")],
        string="Canteen category",
    )


class PosConfig(models.Model):
    _inherit = "pos.config"

    canteen_qr_enabled = fields.Boolean(string="Canteen QR ordering")
    takeaway_qr_token = fields.Char(
        default=lambda self: token_urlsafe(24), copy=False, index=True,
        groups="point_of_sale.group_pos_manager,canteen_management.group_canteen_manager",
    )
    _unique_takeaway_qr = models.Constraint("UNIQUE(takeaway_qr_token)", "The takeaway QR must be unique.")

    def action_canteen_takeaway_qr(self):
        self.ensure_one()
        self.check_access("read")
        if not self.env.user.has_group("canteen_management.group_canteen_manager"):
            raise AccessError(_("Only the canteen manager can open QR setup."))
        if not self.canteen_qr_enabled:
            raise AccessError(_("Enable canteen QR ordering first."))
        if not self.takeaway_qr_token:
            self.check_access("write")
            self.takeaway_qr_token = token_urlsafe(24)
        return {"type": "ir.actions.act_url", "url": f"/canteen/qr-code/{self.takeaway_qr_token}", "target": "new"}


class RestaurantTable(models.Model):
    _inherit = "restaurant.table"

    qr_token = fields.Char(
        default=lambda self: token_urlsafe(24), copy=False, index=True,
        groups="point_of_sale.group_pos_manager,canteen_management.group_canteen_manager",
    )
    _unique_table_qr = models.Constraint("UNIQUE(qr_token)", "The table QR must be unique.")

    def action_canteen_table_qr(self):
        self.ensure_one()
        self.check_access("read")
        if not self.env.user.has_group("canteen_management.group_canteen_manager"):
            raise AccessError(_("Only the canteen manager can open QR setup."))
        if not self.qr_token:
            self.check_access("write")
            self.qr_token = token_urlsafe(24)
        return {"type": "ir.actions.act_url", "url": f"/canteen/qr-code/{self.qr_token}", "target": "new"}
