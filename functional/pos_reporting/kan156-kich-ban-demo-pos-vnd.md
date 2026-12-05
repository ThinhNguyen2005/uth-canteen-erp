# KAN-156 (ERP-34) — Kịch bản demo thực tế POS & Reporting (VND) và bằng chứng diễn tập

> **Bổ sung ngày 05/12/2026:** Ảnh trực tiếp và báo cáo ca được đính kèm [KAN-156](https://nguyenthinhk52005.atlassian.net/browse/KAN-156). Trên Odoo Education Online với dữ liệu mẫu tiệm bánh: mở ca 0 đồng, chọn 1 Wholemeal loaf giá 3 đồng, thanh toán tiền mặt, đối soát 1 đơn 3 đồng và chênh lệch 0 đồng, sau đó đóng ca. Đây là môi trường Education, không thay thế bằng chứng giao diện cho phiên Community `Main Counter/00033` bên dưới.

**Đối chiếu yêu cầu review #60:** DM-04 ghi nhận chuyển khoản mô phỏng 63.000 đồng, DM-05 tiền mặt 16.000 đồng. Theo số liệu trong bảng bên dưới, tổng trước ưu đãi là 148.000 đồng, giảm giá 7.000 đồng và doanh thu thuần 141.000 đồng; tiền mặt 56.000 đồng, chuyển khoản mô phỏng 85.000 đồng, két cuối ca 556.000 đồng; tài liệu cũ ghi 500.000 đồng đầu ca. Ngày 05/12/2026 đã đối chiếu lại database Community: bốn đơn và báo cáo khớp 141.000 đồng; smoke `kan156-vnd-demo-smoke.py` exit code 0. Sổ tiền mặt bắt đầu 335.000 đồng, có dòng điều chỉnh 165.000 đồng và thu POS 56.000 đồng, kết thúc 556.000 đồng; chưa có bằng chứng giải thích dòng điều chỉnh nên không xác nhận kết luận đầu ca 500.000 đồng hay không chênh lệch từ dữ liệu này. Chuyển khoản là mô phỏng thủ công, không xác nhận giao dịch ngân hàng.

**Kiểm chứng lại Community 05/12/2026:** `kan156-vnd-demo-smoke.py` exit code 0; xác nhận phiên 35 đóng, bốn đơn 134–137 tổng 141.000 đồng, báo cáo POS khớp và phiếu `UTHWH/POS/00002` hoàn tất với 2 sản phẩm. `kan152-vnd-pricelist-regression.py` exit code 0. Đối chiếu thanh toán: tiền mặt 50.000 − 10.000 + 16.000 = 56.000 đồng; chuyển khoản mô phỏng 22.000 + 63.000 = 85.000 đồng. Sổ tiền mặt 335.000 + điều chỉnh 165.000 + thu POS 56.000 = 556.000 đồng; nguồn điều chỉnh cần được xác minh. Ảnh thực tế trên database Community vẫn chưa có; kết quả kiểm tra là ORM và SQL, không phải ảnh diễn tập giao diện.

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Ngày diễn tập & xác minh:** `02/12/2026`.  
**Trạng thái:** **Đã tái kiểm phiên Community `UTH Canteen - Main Counter/00033` và smoke; cần làm rõ dòng điều chỉnh tiền mặt 165.000 VND và bổ sung ảnh giao diện Community — Chờ TV5 review**.

## 1. Chuẩn bị trước buổi demo (Checklist 3 phút)

1. **Môi trường:** Odoo Community 20.0 đang chạy (`http://127.0.0.1:8069`), DB thử nghiệm VND, công ty `KAN147 Test VND` (`VND`).
2. **Quầy & dữ liệu sẵn sàng:**
   - Quầy `UTH Canteen - Main Counter` (ID `11`) đã gắn 2 phương thức: `Tiền mặt (UTH Main Counter)` và `Chuyển khoản mô phỏng (UTH Main Counter)`.
   - Đủ 20 SKU dùng chung chia vào 5 nhóm POS tiếng Việt (`Cơm`, `Bún/Phở`, `Đồ uống`, `Ăn vặt`, `Thức ăn nhanh`).
   - Đã bật `use_pricelist` với 2 bảng giá `Bảng giá niêm yết UTH (VND)` và `Ưu đãi sinh viên UTH 10% (VND)`.
   - Tồn kho `UTH-DRINK-04` (Nước khoáng Aquafina 500ml) tại `UTHWH/Stock` > 10 chai.
3. **Tài khoản demo (không ghi mật khẩu trong tài liệu Git):**
   - Thu ngân: `pos_cashier_test_uth` (chạy bán hàng, mở/đóng ca, minh họa bị chặn sửa cấu hình thanh toán/bảng giá).
   - Quản lý POS: `pos_manager_test_uth` (xem báo cáo doanh thu, cấu hình quầy & duyệt chênh lệch).
4. **Nguyên tắc an toàn demo:** Chỉ dùng số liệu giả lập và phương thức chuyển khoản mô phỏng; tuyệt đối không dùng tiền thật hoặc dữ liệu sinh viên thật.

## 2. Kịch bản trình diễn End-to-End (6 bước — 10 phút) & Kết quả diễn tập thực tế

| Bước | Thời lượng | Thao tác trình diễn trực tiếp | Kết quả diễn tập thực tế (Phiên `UTH Canteen - Main Counter/00033`, ID `35`) | Trạng thái |
| :---: | :---: | --- | --- | :---: |
| **DM-01** | 1 phút | Đăng nhập Thu ngân `pos_cashier_test_uth`, chọn quầy `UTH Canteen - Main Counter`, nhập tiền đầu ca `500.000 VND`, mở phiên. | Tài liệu cũ ghi mở ca 500.000 VND; dữ liệu sổ hiện tại ghi đầu kỳ 335.000 VND và điều chỉnh 165.000 VND, cần làm rõ nguồn điều chỉnh. | **CẦN XÁC MINH** |
| **DM-02** | 1.5 phút | **Bán tiền mặt có trả tiền thừa:** Chọn `1 x UTH-RICE-02` (Cơm tấm sườn bì chả `40.000 VND`), nhập khách đưa `50.000 VND`, kiểm tra tiền thừa `10.000 VND` & hoàn tất. | Order ID `134` (`done`), tổng `40.000 VND`, nhận `50.000`, trả thừa `10.000 VND`. | **PASS** |
| **DM-03** | 1.5 phút | **Bán chuyển khoản mô phỏng:** Chọn `1 x UTH-DRINK-02` (Trà đào cam sả `22.000 VND`), chọn `Chuyển khoản mô phỏng`, thu ngân xác nhận thủ công. | Order ID `135` (`done`), tổng `22.000 VND`, ghi nhận đúng phương thức `bank` mô phỏng, không cộng vào két tiền mặt. | **PASS** |
| **DM-04** | 2 phút | **Áp dụng bảng giá ưu đãi sinh viên 10%:** Đổi bảng giá sang `Ưu đãi sinh viên UTH 10% (VND)`, chọn `2 x UTH-RICE-01` (Cơm gà xối mỡ `35.000` -> `31.500 VND/phần`), thanh toán chuyển khoản mô phỏng. | Order ID `136` (`done`), tổng **`63.000 VND`** (tiết kiệm `7.000 VND`), `list_price` gốc vẫn giữ `35.000 VND`. | **PASS** |
| **DM-05** | 2 phút | **Bán hàng quản lý tồn kho & kiểm tra trừ kho tự động:** Chọn `2 x UTH-DRINK-04` (Aquafina 500ml `8.000 VND`), thanh toán tiền mặt `16.000 VND`, mở phiếu xuất kho POS kiểm tra tồn. | Order ID `137` (`done`, `16.000 VND`), sinh phiếu xuất kho **`UTHWH/POS/00002`** (`done`), tồn `UTH-DRINK-04` tại `UTHWH/Stock` giảm từ **`47` -> `45`** (`-2`). | **PASS** |
| **DM-06** | 2 phút | **Đóng phiên, kiểm đếm két & đối chiếu báo cáo `report.pos.order`:** Đếm tiền mặt cuối ca `556.000 VND` (`500.000 + 40.000 + 16.000`), đối chiếu CK mô phỏng `85.000 VND` (`22.000 + 63.000`), mở Pivot báo cáo doanh thu. | Phiên `closed`, báo cáo khớp 4 đơn = `141.000 VND` (`56.000` TM + `85.000` CK); sổ có điều chỉnh 165.000 VND chưa rõ nguyên nhân, chưa xác nhận chênh lệch ca. | **CẦN XÁC MINH** |

## 3. Xử lý sự cố nhanh trong lúc demo (Fallback Plan)

- Nếu mất kết nối mạng ngoài: toàn bộ hệ thống chạy cục bộ trên `127.0.0.1:8069` + PostgreSQL local nên không phụ thuộc Internet.
- Nếu cần xác minh nhanh trạng thái dữ liệu trước khi thuyết trình: chạy script read-only `functional/pos_reporting/kan156-vnd-demo-smoke.py` để kiểm tra trạng thái phiên, tổng đơn, phiếu xuất và báo cáo của phiên diễn tập `UTH Canteen - Main Counter/00033` ở trạng thái `PASS`.

## 4. Phiếu chờ TV5 review

| Nội dung cần TV5 (`@AnhPhu2306`) duyệt | Trạng thái |
| --- | --- |
| Kịch bản demo 6 bước (`DM-01`..`DM-06`) và kết quả diễn tập thực tế (VND) | Chờ TV5 review |
| Script smoke-test `kan156-vnd-demo-smoke.py` phục vụ kiểm tra trước buổi bảo vệ | Chờ TV5 review |
