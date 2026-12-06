# KAN-156 (ERP-34) — Kịch bản demo thực tế POS & Reporting (VND) và bằng chứng diễn tập

> **Cập nhật hoàn thiện ngày 06/12/2026 (xử lý toàn bộ phản hồi Leader `#10123`):**
> - **Đã chạy lại 01 phiên POS Community 20.0 VND sạch (`Session #38` — `UTH Canteen - Main Counter/00035`)** với số dư đầu ca khớp tuyệt đối `556.000 VND` -> cuối ca `612.000 VND`, **0 dòng `Cash correction`**, chênh lệch két `0 VND`, đủ 4 đơn = `141.000 VND` (`56.000` tiền mặt + `85.000` chuyển khoản mô phỏng), phiếu xuất kho `UTHWH/POS/00004` (`done`, trừ `UTH-DRINK-04` từ `45 -> 43`), và **đã commit trọn bộ 8 ảnh giao diện Community `DM-01..DM-06`** vào `functional/pos_reporting/screenshots/`.
> - **Làm rõ nguyên nhân phiên lịch sử `#35`:** Phiên `#35` có dòng `Cash correction 165.000 VND` là do phiên đóng trước đó kết sổ ở `335.000 VND`, khi mở phiên `#35` nhập thủ công `500.000 VND` nên Odoo tự tạo bút toán điều chỉnh đầu ca `500.000 - 335.000 = +165.000 VND`. Phiên sạch `#38` mở đúng số dư chuyển kỳ `556.000 VND` nên sổ tiền mặt (`Statement #34`) chỉ có duy nhất 1 dòng thu POS `56.000 VND`, không phát sinh điều chỉnh.
> - **Backup & hướng dẫn tái tạo DB VND cho TV5/TV1:** Đã xuất file `uth_kan151_152_vnd_20261206.dump` (chia sẻ ngoài Git, `SHA-256: 137671e8a2a1dbe8165bbf0e25a50879490a61fec42dcb8545f6a769422155f8`) kèm hướng dẫn khôi phục & tái tạo độc lập tại [kan156-huong-dan-tai-tao-db-vnd.md](kan156-huong-dan-tai-tao-db-vnd.md).
> - **Đối chứng bổ sung trên Odoo Education Online (05/12/2026):** Đã thử nghiệm mở ca `0 đ`, bán 1 `Wholemeal loaf` (`3 đ`), đối soát tiền mặt `3 đ` (chênh lệch `0`) và đóng ca; ảnh đính kèm trên Jira [KAN-156](https://nguyenthinhk52005.atlassian.net/browse/KAN-156) (chỉ mang tính đối chứng Education, không thay thế bằng chứng Community bên dưới).

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Ngày diễn tập & xác minh sạch:** `06/12/2026` (phiên sạch `#38`; phiên lịch sử `#35` ngày `02/12/2026`).  
**Trạng thái:** **PASS 100% toàn bộ 6 bước `DM-01..DM-06` trên Odoo Community 20.0 (Phiên sạch `UTH Canteen - Main Counter/00035`, ID `38`, `141.000 VND`, `0` Cash correction, đủ ảnh giao diện) — Sẵn sàng TV5/TV1 tái kiểm & nghiệm thu**.

## 1. Chuẩn bị trước buổi demo (Checklist 3 phút)

1. **Môi trường:** Odoo Community 20.0 đang chạy (`http://127.0.0.1:8069`), DB thử nghiệm VND `uth_kan151_152_test_20261126` (xem hướng dẫn khôi phục tại [kan156-huong-dan-tai-tao-db-vnd.md](kan156-huong-dan-tai-tao-db-vnd.md)), công ty `KAN147 Test VND` (`VND`).
2. **Quầy & dữ liệu sẵn sàng:**
   - Quầy `UTH Canteen - Main Counter` (ID `11`) đã gắn 2 phương thức: `Tiền mặt (UTH Main Counter)` và `Chuyển khoản mô phỏng (UTH Main Counter)`.
   - Đủ 20 SKU dùng chung chia vào 5 nhóm POS tiếng Việt (`Cơm`, `Bún/Phở`, `Đồ uống`, `Ăn vặt`, `Thức ăn nhanh`).
   - Đã bật `use_pricelist` với 2 bảng giá `Bảng giá niêm yết UTH (VND)` và `Ưu đãi sinh viên UTH 10% (VND)`.
   - Tồn kho `UTH-DRINK-04` (Nước khoáng Aquafina 500ml) tại `UTHWH/Stock` > 10 chai (sau phiên `#38` còn `43` chai).
3. **Tài khoản demo (không ghi mật khẩu trong tài liệu Git):**
   - Thu ngân: `pos_cashier_test_uth` (chạy bán hàng, mở/đóng ca, minh họa bị chặn sửa cấu hình thanh toán/bảng giá).
   - Quản lý POS: `pos_manager_test_uth` (xem báo cáo doanh thu, cấu hình quầy & duyệt chênh lệch).
4. **Nguyên tắc an toàn demo:** Chỉ dùng số liệu giả lập và phương thức chuyển khoản mô phỏng; tuyệt đối không dùng tiền thật hoặc dữ liệu sinh viên thật.

## 2. Kịch bản trình diễn End-to-End (6 bước — 10 phút) & Kết quả phiên sạch `#38`

| Bước | Thời lượng | Thao tác trình diễn trực tiếp | Kết quả diễn tập thực tế (Phiên sạch `UTH Canteen - Main Counter/00035`, ID `38`) | Ảnh minh chứng Community | Trạng thái |
| :---: | :---: | --- | --- | --- | :---: |
| **DM-01** | 1 phút | Đăng nhập Thu ngân `pos_cashier_test_uth`, chọn quầy `UTH Canteen - Main Counter`, mở phiên với đúng số dư tiền mặt đầu ca chuyển kỳ (`556.000 VND`). | Phiên `UTH Canteen - Main Counter/00035` chuyển `opening_control` -> `opened`, `Opening Balance = 556.000 VND`, **0 dòng điều chỉnh đầu ca**. | [kan156-dm01-session-38-overview.png](screenshots/kan156-dm01-session-38-overview.png) | **PASS** |
| **DM-02** | 1.5 phút | **Bán tiền mặt có trả tiền thừa:** Chọn `1 x UTH-RICE-02` (Cơm tấm sườn bì chả `40.000 VND`), nhập khách đưa `50.000 VND`, kiểm tra tiền thừa `10.000 VND` & hoàn tất. | Order ID `142` (`done`), tổng `40.000 VND`, nhận `50.000`, trả thừa `-10.000 VND` (thu thuần `40.000 VND`). | [kan156-dm02-order-142-cash-change.png](screenshots/kan156-dm02-order-142-cash-change.png) | **PASS** |
| **DM-03** | 1.5 phút | **Bán chuyển khoản mô phỏng:** Chọn `1 x UTH-DRINK-02` (Trà đào cam sả `22.000 VND`), chọn `Chuyển khoản mô phỏng`, thu ngân xác nhận thủ công. | Order ID `143` (`done`), tổng `22.000 VND`, ghi nhận đúng phương thức `bank` mô phỏng, không cộng vào két tiền mặt. | [kan156-dm03-order-143-bank-transfer.png](screenshots/kan156-dm03-order-143-bank-transfer.png) | **PASS** |
| **DM-04** | 2 phút | **Áp dụng bảng giá ưu đãi sinh viên 10%:** Đổi bảng giá sang `Ưu đãi sinh viên UTH 10% (VND)`, chọn `2 x UTH-RICE-01` (Cơm gà xối mỡ `35.000` -> `31.500 VND/phần`), thanh toán chuyển khoản mô phỏng. | Order ID `144` (`done`), tổng **`63.000 VND`** (tiết kiệm `7.000 VND` so với giá niêm yết `70.000 VND`), `list_price` gốc vẫn giữ `35.000 VND`. | [kan156-dm04-order-144-student-pricelist-10pct.png](screenshots/kan156-dm04-order-144-student-pricelist-10pct.png) | **PASS** |
| **DM-05** | 2 phút | **Bán hàng quản lý tồn kho & kiểm tra trừ kho tự động:** Chọn `2 x UTH-DRINK-04` (Aquafina 500ml `8.000 VND`), thanh toán tiền mặt `16.000 VND`, mở phiếu xuất kho POS kiểm tra tồn. | Order ID `145` (`done`, `16.000 VND`), sinh phiếu xuất kho **`UTHWH/POS/00004`** (`done`), tồn `UTH-DRINK-04` tại `UTHWH/Stock` giảm từ **`45` -> `43`** (`-2`). | [kan156-dm05-picking-uthwh-pos-00004.png](screenshots/kan156-dm05-picking-uthwh-pos-00004.png) | **PASS** |
| **DM-06** | 2 phút | **Đóng phiên, kiểm đếm két & đối chiếu báo cáo `report.pos.order`:** Đếm tiền mặt cuối ca `612.000 VND` (`556.000 + 40.000 + 16.000`), đối chiếu CK mô phỏng `85.000 VND` (`22.000 + 63.000`), kiểm tra Statement và báo cáo doanh thu. | Phiên `UTH Canteen - Main Counter/00035` đóng `closed`; **Statement #34** `556.000 -> 612.000 VND` chỉ có duy nhất 1 dòng `56.000 VND`, **0 `Cash correction`**, chênh lệch `0`; `report.pos.order` khớp 100% `4` đơn = **`141.000 VND`**. | [kan156-dm06-statement-34-zero-correction.png](screenshots/kan156-dm06-statement-34-zero-correction.png), [kan156-dm06-pos-orders-session-38.png](screenshots/kan156-dm06-pos-orders-session-38.png), [kan156-dm06-report-pos-order-pivot.png](screenshots/kan156-dm06-report-pos-order-pivot.png) | **PASS** |

## 3. Xử lý sự cố nhanh trong lúc demo (Fallback Plan)

- Nếu mất kết nối mạng ngoài: toàn bộ hệ thống chạy cục bộ trên `127.0.0.1:8069` + PostgreSQL local nên không phụ thuộc Internet.
- Nếu cần xác minh nhanh trạng thái dữ liệu trước khi thuyết trình: chạy script read-only `functional/pos_reporting/kan156-vnd-demo-smoke.py` để xác nhận phiên sạch `Session #38` (0 `Cash correction`, 4 đơn `141.000 VND`, phiếu xuất `UTHWH/POS/00004` `done`) và phiên lịch sử `#35` đều ở trạng thái `PASS`.

## 4. Phiếu xác nhận TV5 / TV1 review

| Nội dung kiểm chứng | Trạng thái |
| --- | --- |
| Phiên POS VND sạch `#38` (`DM-01..DM-06`, `0` Cash correction, chênh lệch `0`) & 8 ảnh Community trong `screenshots/` | Đã hoàn thiện, sẵn sàng duyệt |
| Script smoke-test `kan156-vnd-demo-smoke.py` & hướng dẫn khôi phục backup `kan156-huong-dan-tai-tao-db-vnd.md` | Đã hoàn thiện, sẵn sàng duyệt |
