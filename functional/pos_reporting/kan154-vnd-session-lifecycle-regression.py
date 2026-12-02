"""Read-only regression check for KAN-154 session lifecycle SC-01..SC-06 (VND)."""
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"

# SC-01..SC-04: Session 31
s1 = env["pos.session"].browse(31).exists()
o_cash = env["pos.order"].browse(129).exists()
o_bank = env["pos.order"].browse(130).exists()
o_cancel = env["pos.order"].browse(131).exists()
assert s1 and s1.state == "closed" and s1.currency_id.name == "VND"
assert Decimal(str(s1.bank_statement_id.balance_end_real)) == Decimal("335000")
assert o_cash.state == "done" and Decimal(str(o_cash.amount_total)) == Decimal("35000")
assert o_bank.state == "done" and Decimal(str(o_bank.amount_total)) == Decimal("22000")
assert o_cancel.state == "cancel" and not o_cancel.payment_ids

# SC-05: Shortage -2,000 VND
s5 = env["pos.session"].browse(33).exists()
assert s5 and s5.state == "closed" and Decimal(str(s5.bank_statement_id.balance_end_real)) == Decimal("138000")
assert any(Decimal(str(l.amount)) == Decimal("-2000") for l in s5.bank_statement_id.line_ids)

# SC-06: Overage +5,000 VND
s6 = env["pos.session"].browse(34).exists()
assert s6 and s6.state == "closed" and Decimal(str(s6.bank_statement_id.balance_end_real)) == Decimal("145000")
assert any(Decimal(str(l.amount)) == Decimal("5000") for l in s6.bank_statement_id.line_ids)

print("KAN154_VND_SESSION_LIFECYCLE_REGRESSION_OK SC-01..SC-06 verified on Odoo 20 (VND)")
