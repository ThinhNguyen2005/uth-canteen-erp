"""Read-only regression check for KAN-153 POS reporting reconciliation (BC-01..BC-05, VND)."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
pos = env["pos.config"].with_company(company).search(
    [("name", "=", "UTH Canteen - Main Counter"), ("company_id", "=", company.id)], limit=1
)
sessions = env["pos.session"].with_company(company).search([("config_id", "=", pos.id), ("state", "=", "closed")])
done_orders = env["pos.order"].with_company(company).search([("session_id", "in", sessions.ids), ("state", "=", "done")])
report_rows = env["report.pos.order"].with_company(company).search([("session_id", "in", sessions.ids), ("state", "=", "done")])
payments = env["pos.payment"].with_company(company).search([("pos_order_id", "in", done_orders.ids)])

assert len(sessions) == 4
assert len(done_orders) == 36
assert len(set(report_rows.mapped("order_id").ids)) == 36

sum_orders = sum(Decimal(str(o.amount_total)) for o in done_orders)
sum_report = sum(Decimal(str(r.price_total)) for r in report_rows)
sum_lines = sum(Decimal(str(l.price_subtotal_incl)) for l in done_orders.mapped("lines"))
sum_payments = sum(Decimal(str(p.amount)) for p in payments)

assert sum_orders == sum_report == sum_lines == sum_payments == Decimal("1387000")

print("KAN153_VND_REPORTING_REGRESSION_OK 4 sessions, 36 done orders, 1387000 VND reconciled across orders/lines/payments/report.pos.order")
