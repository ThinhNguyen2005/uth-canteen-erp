# KAN-150 (ERP-28) — Đồng bộ & đối chiếu catalog dùng chung 20 SKU và tồn kho POS (VND)

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Trạng thái:** **Đã hoàn tất đồng bộ 20/20 SKU dùng chung với 5 nhóm POS tiếng Việt, xuất bảng đối chiếu `product-mapping.csv`, và kiểm thử thực tế 4/4 ca `SP-01`..`SP-04` (bao gồm trừ tồn kho thực tế `UTH-DRINK-04` giảm đúng 3 đơn vị qua phiếu xuất `UTHWH/POS/00001`) — Chờ TV1 & TV2 review**.

## 1. Phạm vi đồng bộ catalog dùng chung

- **Nguồn chuẩn TV2:** `functional/purchase_inventory/products.csv` (20 SKU, không tạo bản ghi trùng).
- **Công ty & kho thử:** `KAN147 Test VND` (`VND`), kho `UTH Canteen VND Warehouse`, vị trí nguồn `UTHWH/Stock`, module `stock` + `pos_stock` đã kích hoạt trên Odoo Community 20.0.
- **5 nhóm POS đã đồng bộ (`pos.category`):** `Cơm`, `Bún/Phở`, `Đồ uống`, `Ăn vặt`, `Thức ăn nhanh`.
- **Bảng đối chiếu đầy đủ 20 SKU:** [product-mapping.csv](product-mapping.csv).
- **Script tái kiểm read-only:** `functional/pos_reporting/kan150-vnd-catalog-stock-regression.py`.

## 2. Kết quả thực thi 4/4 ca nghiệm thu (`SP-01`..`SP-04`)

| ID | Kiểm tra | Bằng chứng thực tế trên Odoo 20 (VND) | Kết quả |
| --- | --- | --- | :---: |
| SP-01 | Đối chiếu 20 SKU/external ID trong catalog TV2 với bản ghi Odoo | Đủ 20/20 SKU duy nhất (`default_code`), khớp 100% tên sản phẩm, đơn vị `uom.product_uom_unit` và giá VND; không phát sinh bản ghi trùng. | **PASS** |
| SP-02 | Kiểm tra toàn bộ 20 SKU bật bán trên POS và gắn đúng 5 nhóm POS | 20/20 SKU có `available_in_pos = True` và gắn đúng 1 trong 5 nhóm `Cơm`, `Bún/Phở`, `Đồ uống`, `Ăn vặt`, `Thức ăn nhanh` (chi tiết trong `product-mapping.csv`). | **PASS** |
| SP-03 | Bán 3 đơn vị SKU quản lý tồn kho (`UTH-DRINK-04` — Nước khoáng Aquafina 500ml) và đối chiếu phiếu xuất + tồn trước/sau (`TC-POS-09`) | Phiên `UTH Canteen - Main Counter/00026` (ID `26`), đơn ID `91` (`done`, `59.000 VND`); phiếu xuất kho `UTHWH/POS/00001` trạng thái `done`; tồn tại `UTHWH/Stock` giảm từ `50` xuống `47` (giảm đúng **`3`** đơn vị). | **PASS** |
| SP-04 | Kiểm tra món chế biến không theo dõi tồn kho thành phẩm (`UTH-RICE-01`) trong cùng đơn hàng | Cùng đơn ID `91` bán `1 x UTH-RICE-01` (`35.000 VND`, `stock_managed = no`) hoàn tất thanh toán bình thường, không gây lỗi chặn tồn kho thành phẩm. | **PASS** |

## 3. Phiếu chờ review

| Người review | Nội dung cần xác nhận | Trạng thái |
| --- | --- | --- |
| **TV2 (`@TN-Kieran` — Trọng Nghĩa)** | Xác nhận bảng ánh xạ 20 SKU (`product-mapping.csv`), phân loại SKU quản lý tồn (`UTH-DRINK-04`) vs. món chế biến và phiếu xuất `UTHWH/POS/00001`. | Chờ review |
| **TV1 (`@thangvn0987` — Minh Thắng)** | Duyệt kết quả đồng bộ catalog + kiểm chứng trừ tồn kho `SP-01`..`SP-04` (`TC-POS-09`) cho KAN-150. | Chờ review |
