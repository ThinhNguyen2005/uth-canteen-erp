# KAN-151 (ERP-29) — Kết quả kiểm thử 30 giao dịch POS (VND) và đối chiếu báo cáo

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã thực thi đủ 30 đơn POS hoàn tất bằng tiền tệ VND + 1 ca biên đơn nháp hủy trên quầy `UTH Canteen - Main Counter`, đối chiếu khớp 100% với `report.pos.order` và sổ tiền mặt cuối ca — Chờ TV1 review**.

## 1. Thông tin phiên kiểm thử (01/12/2026)

- **Phiên bản:** Odoo Community 20.0 + PostgreSQL 18.4, database `uth_kan151_152_test_20261126`.
- **Công ty & tiền tệ:** `KAN147 Test VND` (`VND`).
- **Quầy POS:** `UTH Canteen - Main Counter` (ID `11`).
- **Tài khoản thực hiện:** Thu ngân `pos_cashier_test_uth` (ID `15`).
- **Phiên POS:** `UTH Canteen - Main Counter/00027` (ID `27`, trạng thái `closed`).
- **Dữ liệu chi tiết 30 đơn:** [kan151-don-thuc-te-vnd-20261201.csv](kan151-don-thuc-te-vnd-20261201.csv).
- **Script tái kiểm read-only:** `functional/pos_reporting/kan151-vnd-30orders-regression.py`.

## 2. Cơ cấu 30 giao dịch & ca biên đã thực thi

- **22 đơn Tiền mặt (`Tiền mặt (UTH Main Counter)`):**
  - `DON-01`..`DON-08`: 8 đơn 1 món.
  - `DON-09`..`DON-15`: 7 đơn nhiều món (2 dòng/đơn).
  - `DON-16`..`DON-22`: 7 đơn tiền mặt có trả tiền thừa (ghi nhận tiền khách đưa và tiền thừa trả lại, doanh thu ghi đúng tổng đơn).
  - **Tổng doanh thu Tiền mặt:** **`771,000 VND`** (đổi dấu phẩy sang chấm khi đọc: `771000` VND).
- **8 đơn Chuyển khoản mô phỏng (`Chuyển khoản mô phỏng (UTH Main Counter)`):**
  - `DON-23`..`DON-26`: 4 đơn 1 món.
  - `DON-27`..`DON-30`: 4 đơn nhiều món (2 dòng/đơn).
  - **Tổng doanh thu Chuyển khoản mô phỏng:** **`315,000 VND`**.
- **Ca biên đơn nháp hủy (không tính vào doanh thu/số đơn):**
  - Đơn ID `122`: tạo 1 món `UTH-RICE-01`, sửa số lượng lên 2 (`70.000 VND`), sau đó hủy (`state = cancel`, `0` thanh toán). Xác nhận bị loại trừ hoàn toàn khỏi `30` đơn hoàn tất và báo cáo doanh thu.

## 3. Bảng đối chiếu tổng hợp (`TC-POS-08`, `TC-POS-10`, `TC-POS-11`)

| Chỉ tiêu đối chiếu | Nguồn gốc (`pos.order` / `pos.order.line`) | Báo cáo (`report.pos.order` / `bank_statement_id`) | Chênh lệch | Kết quả |
| --- | ---: | ---: | ---: | :---: |
| Số mã đơn duy nhất (`state = done`) | `30` | `30` | `0` | **PASS** |
| Tổng doanh thu toàn phiên (VND) | `1,086,000` | `1,086,000` | `0` | **PASS** |
| Tổng thu Tiền mặt (22 đơn, VND) | `771,000` | `771,000` | `0` | **PASS** |
| Tổng thu Chuyển khoản mô phỏng (8 đơn, VND) | `315,000` | `315,000` | `0` | **PASS** |
| Đối soát két tiền mặt cuối ca (`500.000 + 771,000`) | `1,271,000` | `1,271,000` | `0` | **PASS** |

## 4. Đối chiếu số lượng bán theo từng SKU (`TC-POS-11`)

| Mã SKU | Tổng số lượng trên `pos.order.line` | Tổng số lượng đối chiếu báo cáo | Chênh lệch |
| --- | ---: | ---: | ---: |
| `UTH-DRINK-01` | 3 | 3 | `0` |
| `UTH-DRINK-02` | 2 | 2 | `0` |
| `UTH-DRINK-03` | 2 | 2 | `0` |
| `UTH-DRINK-04` | 1 | 1 | `0` |
| `UTH-DRINK-05` | 2 | 2 | `0` |
| `UTH-FAST-01` | 2 | 2 | `0` |
| `UTH-FAST-02` | 2 | 2 | `0` |
| `UTH-NOODLE-01` | 2 | 2 | `0` |
| `UTH-NOODLE-02` | 2 | 2 | `0` |
| `UTH-NOODLE-03` | 2 | 2 | `0` |
| `UTH-NOODLE-04` | 1 | 1 | `0` |
| `UTH-RICE-01` | 3 | 3 | `0` |
| `UTH-RICE-02` | 3 | 3 | `0` |
| `UTH-RICE-03` | 2 | 2 | `0` |
| `UTH-RICE-04` | 2 | 2 | `0` |
| `UTH-RICE-05` | 1 | 1 | `0` |
| `UTH-SNACK-01` | 2 | 2 | `0` |
| `UTH-SNACK-02` | 3 | 3 | `0` |
| `UTH-SNACK-03` | 2 | 2 | `0` |
| `UTH-SNACK-04` | 2 | 2 | `0` |

## 5. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Danh sách 30 đơn thực tế VND (`kan151-don-thuc-te-vnd-20261201.csv`) và ca biên hủy đơn nháp | Chờ TV1 review |
| Kết quả đối soát `report.pos.order`, sổ tiền mặt cuối ca và số lượng từng SKU (`TC-POS-10`, `TC-POS-11`) | Chờ TV1 review |
