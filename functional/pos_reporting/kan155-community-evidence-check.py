"""Read-only evidence check backing KAN-155 Odoo Community 20.0 capability matrix."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"

# Verify core Community 20.0 modules installed
installed = set(
    env["ir.module.module"].search([("name", "in", ["point_of_sale", "stock", "pos_stock", "canteen_management"]), ("state", "=", "installed")]).mapped("name")
)
assert installed == {"point_of_sale", "stock", "pos_stock", "canteen_management"}, installed

company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
pos = env["pos.config"].with_company(company).search([("name", "=", "UTH Canteen - Main Counter"), ("company_id", "=", company.id)], limit=1)
assert pos and pos.use_pricelist and len(pos.payment_method_ids) == 2

closed_sessions = env["pos.session"].with_company(company).search([("config_id", "=", pos.id), ("state", "=", "closed")])
done_orders = env["pos.order"].with_company(company).search([("session_id", "in", closed_sessions.ids), ("state", "=", "done")])
pickings = env["stock.picking"].with_company(company).search([("pos_order_id", "in", done_orders.ids), ("state", "=", "done")])

assert len(closed_sessions) >= 7
assert len(done_orders) >= 40
assert len(pickings) >= 2

print(
    f"KAN155_COMMUNITY_EVIDENCE_OK modules={len(installed)} closed_sessions={len(closed_sessions)} "
    f"done_orders={len(done_orders)} stock_pickings={len(pickings)}"
)
