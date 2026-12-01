# KAN-153 (ERP-31) — Báo cáo doanh thu POS theo phiên, nhóm món, SKU & phương thức thanh toán (VND)

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã tổng hợp & đối chiếu chéo 100% báo cáo doanh thu POS (VND) trên toàn bộ `4` phiên của quầy `UTH Canteen - Main Counter` (`36` đơn hoàn tất = `1,387,000 VND`, chênh lệch `0`) — Chờ TV1 review**.

## 1. Phạm vi & nguồn dữ liệu đối chiếu (01/12/2026)

- **Môi trường:** Odoo Community 20.0 + PostgreSQL 18.4, DB `uth_kan151_152_test_20261126`, công ty `KAN147 Test VND` (`VND`), quầy `UTH Canteen - Main Counter` (ID `11`).
- **Phạm vi đối chiếu:** Toàn bộ `4` phiên đã đóng (`Sessions #25, #26, #27, #28`), `36` đơn trạng thái `done` (loại trừ `1` đơn nháp đã hủy `state = cancel`).
- **Tệp dữ liệu CSV báo cáo đính kèm:**
  - [kan153-bao-cao-theo-mon-vnd.csv](kan153-bao-cao-theo-mon-vnd.csv) — Doanh thu & sản lượng theo từng SKU.
  - [kan153-bao-cao-theo-phuong-thuc-vnd.csv](kan153-bao-cao-theo-phuong-thuc-vnd.csv) — Doanh thu theo phương thức thanh toán.
- **Script tái kiểm read-only:** `functional/pos_reporting/kan153-vnd-reporting-regression.py`.

## 2. Đối chiếu doanh thu theo phiên (`BC-01`: `pos.order` vs `report.pos.order`)

| Phiên POS | Số đơn (`done`) | Tổng `pos.order` (VND) | Tổng `report.pos.order` (VND) | Chênh lệch | Chốt két TM (VND) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `UTH Canteen - Main Counter/00025` (ID `25`) | 2 | `57,000` | `57,000` | `0` | `235,000` |
| `UTH Canteen - Main Counter/00026` (ID `26`) | 1 | `59,000` | `59,000` | `0` | `159,000` |
| `UTH Canteen - Main Counter/00027` (ID `27`) | 30 | `1,086,000` | `1,086,000` | `0` | `1,271,000` |
| `UTH Canteen - Main Counter/00028` (ID `28`) | 3 | `185,000` | `185,000` | `0` | `151,000` |
| **TỔNG CỘNG** | **`36`** | **`1,387,000`** | **`1,387,000`** | **`0`** | — |

## 3. Doanh thu & sản lượng theo nhóm món (`BC-02`: `pos.category`)

| Nhóm món POS | Tổng số lượng bán | Doanh thu (VND) |
| --- | ---: | ---: |
| Cơm | 16 | `571,000` |
| Bún/Phở | 9 | `308,000` |
| Äá»“ uá»‘ng | 17 | `236,000` |
| Ăn vặt | 9 | `148,000` |
| Thức ăn nhanh | 4 | `124,000` |
| **TỔNG CỘNG** | **55** | **`1,387,000`** |

## 4. Doanh thu theo phương thức thanh toán (`BC-03`: `pos.payment`)

| Phương thức thanh toán | Số đơn thanh toán | Tổng thực thu (VND) |
| --- | ---: | ---: |
| Chuyển khoản mô phỏng (UTH Main Counter) (`bank`) | 11 | `471,000` |
| Tiền mặt (UTH Main Counter) (`cash`) | 25 | `916,000` |
| **TỔNG CỘNG** | **`36`** | **`1,387,000`** |

## 5. Tổng hợp kết quả nghiệm thu (`BC-01`..`BC-05`)

| ID | Nội dung kiểm tra | Kết quả thực tế | Trạng thái |
| --- | --- | --- | :---: |
| BC-01 | Đối chiếu số đơn duy nhất & tổng doanh thu giữa `pos.order` và `report.pos.order` | `36` đơn = `1,387,000 VND`, khớp 100% (diff `0`), loại trừ đơn hủy. | **PASS** |
| BC-02 | Đối chiếu doanh thu & số lượng theo 5 nhóm món và 20 SKU | Tổng theo nhóm món = tổng theo SKU = `1,387,000 VND` (diff `0`). | **PASS** |
| BC-03 | Đối chiếu doanh thu theo phương thức thanh toán (`pos.payment`) | Tiền mặt + Chuyển khoản mô phỏng = `1,387,000 VND` (diff `0`). | **PASS** |
| BC-04 | Đối chiếu tồn kho SKU quản lý tồn (`UTH-DRINK-04`) tại `UTHWH/Stock` | Tồn kho hiện tại ghi nhận chính xác `47` đơn vị sau phiếu xuất `UTHWH/POS/00001`. | **PASS** |
| BC-05 | Xuất bộ dữ liệu CSV báo cáo & chạy script tái kiểm read-only | Đã xuất 2 file CSV sạch UTF-8 và chạy `kan153-vnd-reporting-regression.py` PASS 100%. | **PASS** |

## 6. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Báo cáo doanh thu theo phiên, nhóm món, SKU & phương thức thanh toán (VND) | Chờ TV1 review |
| Hai tệp CSV báo cáo và kết quả tái kiểm `kan153-vnd-reporting-regression.py` | Chờ TV1 review |
