"""Read-only regression check for KAN-152 VND student pricelist and UD-01..UD-05."""
from decimal import Decimal
from odoo.exceptions import AccessError

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
assert company and company.currency_id.name == "VND"

pos = env["pos.config"].with_company(company).search(
    [("name", "=", "UTH Canteen - Main Counter"), ("company_id", "=", company.id)], limit=1
)
pl_std = env["product.pricelist"].browse(6).exists()
pl_student = env["product.pricelist"].browse(7).exists()
assert pos and pos.use_pricelist and pl_std in pos.available_pricelist_ids and pl_student in pos.available_pricelist_ids

rice1 = env["product.product"].with_company(company).search([("company_id", "=", company.id), ("default_code", "=", "UTH-RICE-01")], limit=1)
water = env["product.product"].with_company(company).search([("company_id", "=", company.id), ("default_code", "=", "UTH-DRINK-04")], limit=1)
assert Decimal(str(pl_student._get_product_price(rice1, 2))) == Decimal("31500")
assert Decimal(str(pl_student._get_product_price(rice1, 1))) == Decimal("35000")
assert Decimal(str(pl_student._get_product_price(water, 2))) == Decimal("8000")
assert Decimal(str(rice1.list_price)) == Decimal("35000")

s = env["pos.session"].browse(28).exists()
o1 = env["pos.order"].browse(123).exists()
o2 = env["pos.order"].browse(124).exists()
o3 = env["pos.order"].browse(125).exists()
assert s and s.state == "closed" and Decimal(str(s.bank_statement_id.balance_end_real)) == Decimal("151000")
assert o1.state == "done" and Decimal(str(o1.amount_total)) == Decimal("63000") and o1.pricelist_id == pl_student
assert o2.state == "done" and Decimal(str(o2.amount_total)) == Decimal("51000") and o2.pricelist_id == pl_student
assert o3.state == "done" and Decimal(str(o3.amount_total)) == Decimal("71000") and o3.pricelist_id == pl_student

cashier = env["res.users"].search([("login", "=", "pos_cashier_test_uth")], limit=1)
blocked = False
try:
    pl_student.with_user(cashier).with_context(allowed_company_ids=[company.id]).with_company(company).check_access("write")
except AccessError:
    blocked = True
assert blocked, "Cashier must not edit product.pricelist"

print("KAN152_VND_PRICELIST_REGRESSION_OK UD-01..UD-05 verified on Odoo 20 (VND)")
