# KAN-149 (ERP-27) — Cấu hình quầy POS và kiểm thử vận hành (VND)

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã hoàn tất cấu hình quầy POS, phương thức thanh toán, tài khoản phân quyền và thực thi 6/6 ca kiểm thử `CF-01`..`CF-06` bằng tiền tệ VND trên Odoo Community 20.0 (PASS 100%) — Chờ TV1 review**.

## 1. Thông tin môi trường & cấu hình đã triển khai (01/12/2026)

- **Phiên bản:** Odoo Community 20.0 + PostgreSQL 18.4, database thử độc lập `uth_kan151_152_test_20261126`.
- **Công ty & tiền tệ:** `KAN147 Test VND` (tiền tệ `VND`).
- **Quầy POS:** `UTH Canteen - Main Counter` (ID `11`), loại điều chuyển kho `PoS Orders` (kho `UTH Canteen VND Warehouse`, vị trí nguồn `UTHWH/Stock`).
- **Phương thức thanh toán gắn riêng cho quầy:**
  1. `Tiền mặt (UTH Main Counter)` (`type = cash`, sổ tiền mặt riêng `UTH Main Counter Cash Journal` mã `UTHMC`).
  2. `Chuyển khoản mô phỏng (UTH Main Counter)` (`type = bank`, không gắn cổng thanh toán thật, thu ngân xác nhận thủ công, không cộng vào két tiền mặt).
- **Tài khoản kiểm thử phân quyền (không lưu mật khẩu trong Git):**
  - Thu ngân: `pos_cashier_test_uth` (ID `15`, nhóm `base.group_user` + `point_of_sale.group_pos_user`).
  - Quản lý POS: `pos_manager_test_uth` (ID `16`, nhóm `base.group_user` + `point_of_sale.group_pos_user` + `point_of_sale.group_pos_manager`).
- **Script tái kiểm read-only:** `functional/pos_reporting/kan149-vnd-setup-regression.py`.

## 2. Kết quả thực thi 6/6 ca nghiệm thu (`CF-01`..`CF-06`)

| ID | Thao tác | Bằng chứng thực tế trên Odoo 20 (VND) | Kết quả |
| --- | --- | --- | :---: |
| CF-01 | Kiểm tra ứng dụng POS (`point_of_sale`, `pos_stock`), công ty VND, quầy `UTH Canteen - Main Counter` và 2 tài khoản phân quyền | Công ty `KAN147 Test VND` (`VND`); quầy ID `11`; tài khoản thu ngân ID `15` và quản lý ID `16` hoạt động đúng phạm vi. | **PASS** |
| CF-02 | Kiểm tra 2 phương thức thanh toán Tiền mặt và Chuyển khoản mô phỏng trên quầy | Quầy gắn đúng 2 phương thức (`cash` sổ `UTHMC` và `bank` mô phỏng, không tích hợp cổng thanh toán/ngân hàng thật). | **PASS** |
| CF-03 | Thu ngân (`pos_cashier_test_uth`) mở phiên đầu ca `200.000 VND`, tạo đơn `UTH-RICE-01` và thanh toán tiền mặt | Phiên `UTH Canteen - Main Counter/00025` (ID `25`); đơn ID `89` (`done`), tổng `35.000 VND`, thanh toán `Tiền mặt (UTH Main Counter)`. | **PASS** |
| CF-04 | Thu ngân tạo đơn `UTH-DRINK-02` và thanh toán bằng phương thức Chuyển khoản mô phỏng | Đơn ID `90` (`done`), tổng `22.000 VND`, phương thức `Chuyển khoản mô phỏng (UTH Main Counter)`, không phát sinh giao dịch ngân hàng thật. | **PASS** |
| CF-05 | Thu ngân kiểm đếm và đóng phiên `UTH Canteen - Main Counter/00025` | Đầu ca `200.000` + bán tiền mặt `35.000` = dự kiến `235.000 VND`; thực đếm `235.000 VND`, chênh lệch `0`; chuyển khoản đối soát riêng `22.000 VND`; phiên chuyển `closed`, 2 đơn chuyển `done`. | **PASS** |
| CF-06 | Kiểm tra ranh giới quyền chỉnh cấu hình thanh toán POS (`TC-POS-12`) | Quản lý (`pos_manager_test_uth`) sửa được `pos.payment.method` thành công; Thu ngân (`pos_cashier_test_uth`) bán được hàng nhưng bị chặn `AccessError` (`You are not allowed to modify 'Point of Sale Payment Method' (pos.payment.method) records.`). | **PASS** |

## 3. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Cấu hình quầy `UTH Canteen - Main Counter` & 2 phương thức thanh toán VND | Chờ TV1 review |
| Kết quả thực thi 6/6 ca `CF-01`..`CF-06` và ranh giới quyền Thu ngân vs. Quản lý POS | Chờ TV1 review |
