"""Read-only smoke verification for KAN-156 E2E demo rehearsal sessions (DM-01..DM-06, VND)."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
assert company, "Missing company KAN147 Test VND"
cenv = env(context={**env.context, "allowed_company_ids": [company.id]})

# 1. Clean VND session #38 (UTH Canteen - Main Counter/00035): ZERO Cash correction lines
s_clean = cenv["pos.session"].with_company(company).browse(38).exists()
assert s_clean and s_clean.company_id == company
assert s_clean.name == "UTH Canteen - Main Counter/00035"
assert s_clean.state == "closed" and s_clean.currency_id.name == "VND"

st_clean = s_clean.bank_statement_id
assert st_clean and st_clean.id == 34
assert Decimal(str(st_clean.balance_start)) == Decimal("556000")
assert Decimal(str(st_clean.balance_end_real)) == Decimal("612000")
assert len(st_clean.line_ids) == 1
assert not any("correction" in (l.payment_ref or "").lower() for l in st_clean.line_ids)
assert Decimal(str(st_clean.line_ids[0].amount)) == Decimal("56000")

clean_orders = cenv["pos.order"].with_company(company).browse([142, 143, 144, 145]).exists()
assert len(clean_orders) == 4
assert all(o.state == "done" and o.session_id == s_clean for o in clean_orders)
assert sum(Decimal(str(o.amount_total)) for o in clean_orders) == Decimal("141000")

o_clean_stock = cenv["pos.order"].with_company(company).browse(145).exists()
assert o_clean_stock and o_clean_stock.session_id == s_clean
assert o_clean_stock.picking_ids and all(pk.state == "done" for pk in o_clean_stock.picking_ids)
assert "UTHWH/POS/00004" in o_clean_stock.picking_ids.mapped("name")

rep_clean = cenv["report.pos.order"].with_company(company).search([("session_id", "=", s_clean.id), ("state", "=", "done")])
assert len(set(rep_clean.mapped("order_id").ids)) == 4
assert sum(Decimal(str(r.price_total)) for r in rep_clean) == Decimal("141000")

# 2. Historical session #35 preserved for audit traceability
s_hist = cenv["pos.session"].with_company(company).browse(35).exists()
assert s_hist and s_hist.company_id == company
assert s_hist.state == "closed" and s_hist.currency_id.name == "VND"
hist_orders = cenv["pos.order"].with_company(company).browse([134, 135, 136, 137]).exists()
assert len(hist_orders) == 4
assert all(o.state == "done" and o.session_id == s_hist for o in hist_orders)
assert sum(Decimal(str(o.amount_total)) for o in hist_orders) == Decimal("141000")

print(
    "KAN156_VND_DEMO_SMOKE_OK Clean Session #38 (0 Cash correction, 556000->612000 VND, "
    "4 orders = 141000 VND, picking UTHWH/POS/00004 done) + Historical Session #35 verified"
)
