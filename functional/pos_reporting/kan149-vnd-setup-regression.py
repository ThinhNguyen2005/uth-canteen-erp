"""Read-only regression check for KAN-149 POS counter setup, roles, and CF-01..CF-06 (VND)."""
from decimal import Decimal
from odoo.exceptions import AccessError

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
assert company and company.currency_id.name == "VND"

pos = env["pos.config"].with_company(company).search(
    [("name", "=", "UTH Canteen - Main Counter"), ("company_id", "=", company.id)], limit=1
)
assert pos and len(pos.payment_method_ids) == 2
assert set(pos.payment_method_ids.mapped("type")) == {"cash", "bank"}

s = env["pos.session"].browse(25).exists()
o_cash = env["pos.order"].browse(89).exists()
o_bank = env["pos.order"].browse(90).exists()
assert s and s.state == "closed" and Decimal(str(s.bank_statement_id.balance_end_real)) == Decimal("235000")
assert o_cash and o_cash.state == "done" and Decimal(str(o_cash.amount_total)) == Decimal("35000")
assert o_bank and o_bank.state == "done" and Decimal(str(o_bank.amount_total)) == Decimal("22000")

cashier = env["res.users"].search([("login", "=", "pos_cashier_test_uth")], limit=1)
manager = env["res.users"].search([("login", "=", "pos_manager_test_uth")], limit=1)
assert cashier and manager
bank_pm = pos.payment_method_ids.filtered(lambda p: p.type == "bank")
blocked = False
try:
    bank_pm.with_user(cashier).with_context(allowed_company_ids=[company.id]).with_company(company).check_access("write")
except AccessError:
    blocked = True
assert blocked, "Cashier must not have write access to pos.payment.method"
bank_pm.with_user(manager).with_context(allowed_company_ids=[company.id]).with_company(company).check_access("write")

print("KAN149_VND_SETUP_REGRESSION_OK CF-01..CF-06 verified on Odoo 20 (VND)")
