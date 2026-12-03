# KAN-154 (ERP-32) — Kiểm thử vòng đời mở/đóng phiên bán hàng POS (VND)

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã hoàn tất kiểm thử 6/6 ca `SC-01`..`SC-06` bằng tiền tệ VND trên Odoo Community 20.0 (PASS 100%) — Chờ TV1 review**.

## 1. Môi trường & phạm vi kiểm thử (02/12/2026)

- **Phiên bản:** Odoo Community 20.0 + PostgreSQL 18.4, DB `uth_kan151_152_test_20261126`, công ty `KAN147 Test VND` (`VND`).
- **Quầy POS & tài khoản:** `UTH Canteen - Main Counter` (ID `11`), thực hiện trực tiếp bằng tài khoản Thu ngân `pos_cashier_test_uth` (ID `15`).
- **Script tái kiểm read-only:** `functional/pos_reporting/kan154-vnd-session-lifecycle-regression.py`.

## 2. Kết quả thực thi 6/6 ca kiểm thử mở/đóng phiên (`SC-01`..`SC-06`)

| ID | Nội dung kiểm thử | Bằng chứng thực tế trên Odoo 20 (VND) | Kết quả |
| --- | --- | --- | :---: |
| SC-01 | Mở phiên từ `opening_control` sang `opened` với tiền đầu ca `300.000 VND` & chặn mở phiên thứ 2 song song trên cùng quầy | Phiên `UTH Canteen - Main Counter/00030` (ID `31`) mở thành công; thao tác tạo phiên thứ 2 song song trên quầy ID `11` bị chặn (`dup_open_blocked = True`). | **PASS** |
| SC-02 | Thanh toán hỗn hợp trong phiên: tiền mặt có trả thừa (`50.000` - `35.000` = `15.000`) & chuyển khoản mô phỏng (`22.000`) | Order ID `129` (`UTH-RICE-01`, `35.000 VND` tiền mặt) và Order ID `130` (`UTH-DRINK-02`, `22.000 VND` chuyển khoản mô phỏng) hoàn tất `paid` -> `done`. | **PASS** |
| SC-03 | Chặn đóng phiên khi còn đơn nháp chưa thanh toán (`draft_orders`), chỉ cho đóng sau khi hủy đơn nháp | Đơn nháp ID `131` chặn `close_session_from_ui` với `type = draft_orders`; sau khi hủy (`state = cancel`, `0` thanh toán), phiên đóng thành công. | **PASS** |
| SC-04 | Đóng phiên khớp chuẩn & kiểm tra chặn đóng lại phiên đã ở trạng thái `closed` | Chốt két `335,000 VND` (`300.000 + 35.000`, diff `0`), chuyển khoản đối soát riêng `22.000 VND`; lần gọi đóng lại thứ 2 bị chặn (`reclose_blocked = True`). | **PASS** |
| SC-05 | Đóng phiên chênh lệch thiếu (`-2.000 VND`: đầu ca `100.000`, bán TM `40.000`, thực đếm `138.000`) | Phiên `UTH Canteen - Main Counter/00031` (ID `33`, `closed`), Order ID `132` (`done`), `balance_end_real = 138.000 VND`, sổ tiền mặt ghi dòng điều chỉnh **`-2.000 VND`**. | **PASS** |
| SC-06 | Đóng phiên chênh lệch thừa (`+5.000 VND`: đầu ca `100.000`, bán TM `40.000`, thực đếm `145.000`) | Phiên `UTH Canteen - Main Counter/00032` (ID `34`, `closed`), Order ID `133` (`done`), `balance_end_real = 145.000 VND`, sổ tiền mặt ghi dòng điều chỉnh **`+5.000 VND`**. | **PASS** |

## 3. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Kết quả kiểm thử vòng đời mở/đóng phiên `SC-01`..`SC-06` và script tái kiểm read-only | Chờ TV1 review |
