"""Read-only regression check for KAN-151 30 VND POS orders and report.pos.order reconciliation."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
assert company and company.currency_id.name == "VND"

s = env["pos.session"].browse(27).exists()
assert s and s.state == "closed" and s.currency_id.name == "VND"

done_orders = env["pos.order"].with_company(company).search([("session_id", "=", s.id), ("state", "=", "done")])
assert len(done_orders) == 30
total_orders = sum(Decimal(str(o.amount_total)) for o in done_orders)
assert total_orders == Decimal("1086000")

cancel_order = env["pos.order"].browse(122).exists()
assert cancel_order and cancel_order.state == "cancel" and not cancel_order.payment_ids

report_rows = env["report.pos.order"].with_company(company).search([("session_id", "=", s.id), ("state", "=", "done")])
assert len(set(report_rows.mapped("order_id").ids)) == 30
report_total = sum(Decimal(str(r.price_total)) for r in report_rows)
assert report_total == total_orders

assert Decimal(str(s.bank_statement_id.balance_end_real)) == Decimal("1271000")

print("KAN151_VND_30ORDERS_REGRESSION_OK 30 done orders, 1 cancelled draft, report.pos.order=1086000 VND verified")
