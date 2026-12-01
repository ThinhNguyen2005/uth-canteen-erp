"""Read-only regression check for KAN-150 20-SKU catalog sync and SP-03 stock deduction (VND)."""
import csv
import os
from decimal import Decimal

assert env.cr.dbname == "uth_kan151_152_test_20261126"
company = env["res.company"].search([("name", "=", "KAN147 Test VND")], limit=1)
assert company and company.currency_id.name == "VND"

with open(os.environ["KAN150_MAPPING_CSV"], encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 20

for row in rows:
    p = env["product.product"].with_company(company).search(
        [("company_id", "=", company.id), ("default_code", "=", row["tv2_internal_reference"])]
    )
    assert len(p) == 1
    assert p.name == row["product_name"]
    assert p.available_in_pos is True
    assert Decimal(str(p.list_price)) == Decimal(row["sale_price_vnd"])
    assert row["pos_category"] in p.pos_categ_ids.mapped("name")

s = env["pos.session"].browse(26).exists()
o = env["pos.order"].browse(91).exists()
assert s and s.state == "closed"
assert o and o.state == "done" and Decimal(str(o.amount_total)) == Decimal("59000")
assert o.picking_ids and all(pk.state == "done" for pk in o.picking_ids)
water = env["product.product"].with_company(company).search(
    [("company_id", "=", company.id), ("default_code", "=", "UTH-DRINK-04")], limit=1
)
wh = env["stock.warehouse"].with_company(company).search([("company_id", "=", company.id)], limit=1)
qty_after = env["stock.quant"].with_company(company)._get_available_quantity(water, wh.lot_stock_id)
assert Decimal(str(qty_after)) == Decimal("47")

print("KAN150_VND_CATALOG_STOCK_REGRESSION_OK 20 SKUs synced & UTH-DRINK-04 stock deduction (-3) verified")
