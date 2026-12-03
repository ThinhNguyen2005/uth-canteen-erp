"""Read-only smoke verification for KAN-156 E2E demo rehearsal session (DM-01..DM-06, VND)."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)

s = env["pos.session"].browse(35).exists()
assert s and s.state == "closed" and s.currency_id.name == "VND"
assert Decimal(str(s.bank_statement_id.balance_end_real)) == Decimal("556000")

orders = env["pos.order"].browse([134, 135, 136, 137]).exists()
assert len(orders) == 4 and all(o.state == "done" for o in orders)
assert sum(Decimal(str(o.amount_total)) for o in orders) == Decimal("141000")

o_stock = env["pos.order"].browse(137)
assert o_stock.picking_ids and all(pk.state == "done" for pk in o_stock.picking_ids)

rep = env["report.pos.order"].with_company(company).search([("session_id", "=", s.id), ("state", "=", "done")])
assert len(set(rep.mapped("order_id").ids)) == 4
assert sum(Decimal(str(r.price_total)) for r in rep) == Decimal("141000")

print("KAN156_VND_DEMO_SMOKE_OK Session #35, 4 demo orders = 141000 VND, stock picking verified")
