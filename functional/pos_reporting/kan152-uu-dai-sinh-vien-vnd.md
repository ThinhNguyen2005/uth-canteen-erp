# KAN-152 (ERP-30) — Cấu hình bảng giá ưu đãi sinh viên POS & kiểm thử `UD-01`..`UD-05` (VND)

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã cấu hình bảng giá VND trên quầy `UTH Canteen - Main Counter` và thực thi 5/5 ca kiểm thử `UD-01`..`UD-05` trên Odoo Community 20.0 (PASS 100%) — Chờ TV1 review**.

## 1. Cấu hình Pricelist trên Odoo 20 (VND — 01/12/2026)

- **Môi trường:** Odoo Community 20.0 + PostgreSQL 18.4, DB `uth_kan151_152_test_20261126`, công ty `KAN147 Test VND` (`VND`).
- **Quầy POS:** `UTH Canteen - Main Counter` (ID `11`), bật `use_pricelist = True`.
- **Hai bảng giá khả dụng (`available_pricelist_ids`):**
  1. `Bảng giá niêm yết UTH (VND)` (ID `6` — mặc định `pricelist_id`): giữ nguyên 100% giá niêm yết gốc.
  2. `Ưu đãi sinh viên UTH 10% (VND)` (ID `7`): giảm **10%** khi mua từ **2 phần** (`min_quantity = 2`) cho `UTH-RICE-01` (`35.000` -> `31.500 VND`) và `UTH-NOODLE-01` (`35.000` -> `31.500 VND`), hiệu lực `01/11/2026` – `31/12/2026`. Không áp dụng cho `UTH-DRINK-04` (`8.000 VND`) và không ghi đè `list_price` gốc.
- **Script tái kiểm read-only:** `functional/pos_reporting/kan152-vnd-pricelist-regression.py`.

## 2. Kết quả thực thi 5/5 ca nghiệm thu (`UD-01`..`UD-05`)

| ID | Tình huống | Bằng chứng thực tế trên Odoo 20 (VND) | Kết quả |
| --- | --- | --- | :---: |
| UD-01 | Kiểm tra bật `use_pricelist`, gắn 2 bảng giá VND & quyền chỉnh sửa bảng giá | Quầy ID `11` có `use_pricelist = True`, 2 bảng giá ID `6` & `7`; Thu ngân (`pos_cashier_test_uth`) bị chặn `AccessError` khi sửa `product.pricelist`. | **PASS** |
| UD-02 | Khách đủ điều kiện (sinh viên), mua `2 x UTH-RICE-01` trong thời hạn hiệu lực | API `_get_product_price(UTH-RICE-01, 2) = 31.500 VND`; Order ID `123` (`done`, phiên `UTH Canteen - Main Counter/00028`) tổng **`63,000 VND`** (giảm 10% từ `70.000`). | **PASS** |
| UD-03 | Ngoài phạm vi ưu đãi (SL 1 < ngưỡng 2, sản phẩm `UTH-DRINK-04` ngoài quy tắc, hoặc bảng giá mặc định) | `UTH-RICE-01` SL 1 = `35.000`, `UTH-DRINK-04` SL 2 = `8.000/chai`; Order ID `124` (`done`, tiền mặt) tổng **`51,000 VND`** (`35.000 + 16.000`, 0 giảm giá); `list_price` gốc giữ nguyên `35.000`. | **PASS** |
| UD-04 | Kết hợp món đủ điều kiện và món ngoài phạm vi trong cùng đơn hàng | Order ID `125` (`done`): `2 x UTH-NOODLE-01` (`31.500 x 2 = 63.000`) + `1 x UTH-DRINK-04` (`8.000`) = **`71,000 VND`**, không cộng dồn sai quy tắc. | **PASS** |
| UD-05 | Thanh toán giả lập (tiền mặt & chuyển khoản mô phỏng), đóng phiên & đối chiếu | Phiên `UTH Canteen - Main Counter/00028` (ID `28`, `closed`): 3 đơn `#123`, `#124`, `#125` chuyển `done`, ghi đúng `pricelist_id = 7`; chốt két tiền mặt `151,000 VND` (`100.000 + 51.000`, diff `0`), chuyển khoản mô phỏng `134.000 VND`. | **PASS** |

## 3. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Cấu hình `product.pricelist` ưu đãi sinh viên 10% (VND) trên quầy `UTH Canteen - Main Counter` | Chờ TV1 review |
| Kết quả thực thi 5/5 ca `UD-01`..`UD-05` và kiểm chứng chặn quyền thu ngân sửa bảng giá | Chờ TV1 review |
