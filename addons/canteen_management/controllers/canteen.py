import io
import json
from uuid import uuid4

import qrcode
from werkzeug.exceptions import Forbidden, NotFound

from odoo import http
from odoo.exceptions import UserError, ValidationError
from odoo.http import request


PRIVATE = [("Cache-Control", "no-store"), ("Referrer-Policy", "no-referrer")]


class CanteenController(http.Controller):
    @http.route("/canteen/qr/<string:token>", auth="public", type="http", methods=["GET"])
    def menu(self, token):
        orders = request.env["pos.order"]
        try:
            session, table = orders._canteen_location(token)
        except ValidationError:
            raise NotFound() from None
        except UserError as error:
            return request.render("canteen_management.canteen_message", {"message": str(error)}, status=409, headers=PRIVATE)
        products = orders._canteen_products(session.config_id)
        dishes = [{
            "id": p.id, "name": p.display_name, "sold_out": p.canteen_is_out_of_stock,
            "price": orders._canteen_unit_price(p, session.config_id),
        } for p in products]
        return request.render("canteen_management.canteen_menu", {
            "dishes": dishes, "location": table.display_name if table else "Quầy mang đi",
            "currency": session.config_id.currency_id.name, "token": token, "key": str(uuid4()),
        }, headers=PRIVATE)

    @http.route("/canteen/api/order/create", auth="public", type="http", methods=["POST"])
    def submit(self, token="", key="", cart=""):
        try:
            if not isinstance(cart, str) or len(cart) > 16000:
                raise ValidationError("Giỏ hàng không hợp lệ.")
            lines = json.loads(cart)
            with request.env.cr.savepoint():
                order, created = request.env["pos.order"]._canteen_submit(token, key, lines)
        except (ValidationError, ValueError) as error:
            return request.make_json_response({"message": str(error)}, status=400, headers=PRIVATE)
        except UserError as error:
            return request.make_json_response({"message": str(error)}, status=409, headers=PRIVATE)
        return request.make_json_response({
            "tracking_url": f"/canteen/order/{order.canteen_tracking_token}",
        }, status=201 if created else 200, headers=PRIVATE)

    @http.route("/canteen/order/<string:token>", auth="public", type="http", methods=["GET"])
    def status(self, token):
        if len(token) != 32:
            raise NotFound()
        order = request.env["pos.order"].sudo().search([("canteen_tracking_token", "=", token)], limit=1)
        if not order:
            raise NotFound()
        return request.render("canteen_management.canteen_status", {
            "reference": order.pos_reference, "state": order.service_state,
            "states": {"received": "Đã nhận đơn", "preparing": "Bếp đang chế biến", "ready": "Sẵn sàng giao",
                       "completed": "Đã giao món", "cancelled": "Đã hủy"},
        }, headers=PRIVATE)

    @http.route("/canteen/qr-code/<string:token>", auth="user", type="http", methods=["GET"])
    def qr_code(self, token):
        if not request.env.user.has_group("canteen_management.group_canteen_manager"):
            raise Forbidden()
        company_ids = request.env.companies.ids
        config = request.env["pos.config"].sudo().search([
            ("takeaway_qr_token", "=", token), ("company_id", "in", company_ids), ("canteen_qr_enabled", "=", True),
        ], limit=1)
        table = request.env["restaurant.table"].sudo().search([
            ("qr_token", "=", token), ("floor_id.pos_config_ids.company_id", "in", company_ids),
        ], limit=1)
        if len(token) != 32 or not (config or table):
            raise NotFound()
        url = request.httprequest.url_root.rstrip("/") + "/canteen/qr/" + token
        image = io.BytesIO()
        qrcode.make(url).save(image, format="PNG")
        return request.make_response(image.getvalue(), headers=PRIVATE + [("Content-Type", "image/png")])

    @staticmethod
    def _kitchen_context():
        user = request.env.user
        kitchen = user.has_group("canteen_management.group_canteen_kitchen")
        cashier = user.has_group("canteen_management.group_canteen_cashier")
        if not (kitchen or cashier):
            raise Forbidden()
        orders = request.env["pos.order"].sudo()
        domain = [("company_id", "in", request.env.companies.ids), ("service_state", "in", ("received", "preparing", "ready"))]
        controls = {}
        if kitchen:
            controls.update(received={"preparing": "Bắt đầu nấu"}, preparing={"ready": "Nấu xong"})
        if cashier:
            controls["ready"] = {"completed": "Đã giao món"}
        return orders, domain, controls

    @http.route("/canteen/kitchen", auth="user", type="http", methods=["GET"])
    def kitchen(self):
        self._kitchen_context()
        return request.render("canteen_management.canteen_kitchen", {}, headers=PRIVATE)

    @http.route("/canteen/kitchen/queue", auth="user", type="http", methods=["GET"])
    def kitchen_queue(self):
        orders, domain, controls = self._kitchen_context()
        tickets = orders.search(domain, order="date_order, id", limit=100)
        return request.make_json_response([{
            "id": ticket.id, "reference": ticket.pos_reference, "state": ticket.service_state,
            "location": ticket.table_id.display_name if ticket.table_id else "Mang đi",
            "lines": [[line.product_id.display_name, line.qty, line.customer_note] for line in ticket.lines],
            "actions": controls.get(ticket.service_state, {}),
        } for ticket in tickets], headers=PRIVATE)

    @http.route("/canteen/kitchen/advance", auth="user", type="http", methods=["POST"])
    def kitchen_advance(self, order_id=0, state=""):
        orders, domain, controls = self._kitchen_context()
        try:
            order_id = int(order_id)
        except (ValueError, TypeError):
            raise NotFound() from None
        order = orders.search(domain + [("id", "=", order_id)], limit=1)
        if not order:
            raise NotFound()
        order.lock_for_update(allow_referencing=True)
        if state not in controls.get(order.service_state, {}):
            return request.make_json_response({"message": "Thao tác không còn khả dụng."}, status=409, headers=PRIVATE)
        order.write({"service_state": state})
        return request.make_json_response({"state": order.service_state}, headers=PRIVATE)

    @http.route("/canteen/kitchen/stock", auth="user", type="http", methods=["GET", "POST"])
    def kitchen_stock(self, product_id=None, sold_out=None):
        if not request.env.user.has_group("canteen_management.group_canteen_kitchen"):
            raise Forbidden()
        products = request.env["product.template"].sudo()
        domain = [("canteen_published", "=", True),
                  ("company_id", "in", [False] + request.env.companies.ids)]
        if request.httprequest.method == "POST":
            try:
                product_id = int(product_id)
            except (ValueError, TypeError):
                raise NotFound() from None
            product = products.search(domain + [("id", "=", product_id)], limit=1)
            if not product or sold_out not in ("0", "1"):
                raise NotFound()
            product.write({"canteen_is_out_of_stock": sold_out == "1"})
            return request.redirect("/canteen/kitchen/stock", code=303)
        return request.render("canteen_management.canteen_stock", {
            "products": products.search(domain, order="name, id"),
        }, headers=PRIVATE)
