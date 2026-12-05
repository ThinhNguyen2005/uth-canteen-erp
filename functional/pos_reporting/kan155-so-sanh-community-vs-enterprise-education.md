# KAN-155 (ERP-33) — So sánh Odoo Community 20.0 và Odoo Enterprise Education (Có bằng chứng thực nghiệm)

> **Cập nhật ngày 05/12/2026:** Đã thử trực tiếp Odoo Education Online và đính kèm ảnh tại [KAN-155](https://nguyenthinhk52005.atlassian.net/browse/KAN-155). Các nhận định bên dưới là kết quả và tài liệu lịch sử; những khẳng định tuyệt đối cần được đối chiếu lại trước khi nghiệm thu. Chưa xác định chính xác phiên bản Education để so sánh cùng phiên bản với Community 20.0.

**Tái kiểm Community ngày 05/12/2026:** `kan155-community-evidence-check.py` chạy thành công, exit code 0: 4 module, 8 ca đóng, 44 đơn hoàn tất, 2 phiếu xuất hoàn tất. `kan152-vnd-pricelist-regression.py` cũng exit code 0. Các kiểm tra này có phạm vi theo assertion của từng script, không xác nhận mọi nhận định tuyệt đối trong bảng lịch sử.

### Thực nghiệm Education ngày 05/12/2026

| Phạm vi | Thao tác và kết quả quan sát | Giới hạn |
| --- | --- | --- |
| Purchase và Inventory | Tạo nhà cung cấp giả lập, xác nhận RFQ thành đơn `P00001` cho 1 Flour; phiếu `WH/IN/00001` liên kết đơn chuyển Sẵn sàng → Hoàn tất, số lượng nhận 1. | Chưa kiểm tra nhận thiếu hoặc số tồn trước và sau. |
| POS | Mở ca với tiền đầu ca 0, chọn 1 sản phẩm mẫu giá 3 đồng, ghi nhận thanh toán tiền mặt và đóng ca; đối soát 1 đơn, tiền mặt 3 đồng, chênh lệch 0. | Dữ liệu mẫu tiệm bánh, chưa chứng minh bảng giá sinh viên, chuyển khoản, hay trừ tồn POS. |

Các ảnh gốc nằm trong Jira vì ảnh hiển thị thông tin tài khoản của môi trường giáo dục. Kết quả này xác nhận các thao tác nêu trên, không chứng minh tính tương đương giữa hai edition hoặc điều kiện sử dụng thương mại.

**Người phụ trách:** Tạ Huy Thiên Văn (TV3).  
**Ngày cập nhật:** `02/12/2026`.  
**Trạng thái:** **Đã cập nhật đầy đủ bằng chứng thực nghiệm VND trên Odoo Community 20.0 (`KAN-146`–`KAN-154`) và chốt khuyến nghị kiến trúc MVP — Chờ TV1 review**.

## 1. Nguồn đối chiếu & nguyên tắc minh bạch bằng chứng

1. **Bằng chứng thực nghiệm trên Odoo Community 20.0 (đã chạy & tái kiểm PASS 100%):**
   - Database thử nghiệm `uth_kan151_152_test_20261126` (PostgreSQL 18.4, tiền tệ `VND`, cài chuẩn `point_of_sale`, `stock`, `pos_stock`, `canteen_management`).
   - Toàn bộ các PR đã được TV1 review & merge vào `develop`: `PR #50` (`KAN-146`), `PR #51` (`KAN-147`), `PR #52` (`KAN-148`), `PR #53` (`KAN-149`), `PR #54` (`KAN-150`), `PR #55` (`KAN-151`), `PR #56` (`KAN-152`), `PR #57` (`KAN-153`), và `KAN-154`.
2. **Nguồn tham khảo chính thức cho Enterprise Education:**
   - [Odoo Editions Comparison](https://www.odoo.com/page/editions): Community mã nguồn mở (LGPL-3, tự host miễn phí); Enterprise thương mại theo giấy phép.
   - [Odoo Education Program](https://www.odoo.com/education/odoo-online): cấp database Enterprise trực tuyến miễn phí có thời hạn phục vụ giảng dạy/đồ án, **không cấp phép vận hành thương mại/production lâu dài**.
   - Bảng cũ bên dưới chủ yếu dựa trên tài liệu; kết quả thực nghiệm mới chỉ gồm các bước trong bảng cập nhật ngày 05/12 ở trên.

## 2. Bảng so sánh chi tiết có bằng chứng

| Tiêu chí / Phân hệ | Odoo Community 20.0 (Đã kiểm chứng thực tế tại dự án) | Odoo Enterprise Education (Tài liệu chính thức Odoo) | Đánh giá cho UTH Canteen ERP |
| --- | --- | --- | --- |
| **1. Giấy phép & chi phí vận hành** | **Miễn phí vĩnh viễn (LGPL-3)**, tự chủ hoàn toàn server Docker/PostgreSQL và dữ liệu nội bộ trường UTH. | Miễn phí có thời hạn cho mục đích học thuật; khi đưa vào vận hành thật phải mua bản quyền theo user/năm. | **Community thắng tuyệt đối** cho vận hành nội bộ trường đại học lâu dài. |
| **2. Quy trình bán hàng POS & mở/đóng ca** | **ĐẠT 100%:** Đã kiểm chứng `POS-01..POS-05` (`KAN-146`), `CL-01..CL-04` (`KAN-148`), `SC-01..SC-06` (`KAN-154`): mở/đóng ca, tiền thừa, hủy đơn nháp, chặn đóng khi còn `draft_orders`, hoàn một phần liên kết `refunded_orderline_id`, điều chỉnh chênh lệch két. | Có sẵn tính năng POS lõi tương tự, bổ sung một số giao diện nâng cao (Kiosk tự phục vụ, Mobile App Enterprise). | **Community đáp ứng đủ 100% phạm vi MVP** tại quầy thu ngân căn tin. |
| **3. Quản lý 20 SKU dùng chung & trừ tồn kho tự động** | **ĐẠT 100%:** Đã kiểm chứng `KAN-147` & `KAN-150`: đồng bộ 20 SKU vào 5 nhóm POS tiếng Việt, cài `stock` + `pos_stock`, xuất phiếu kho tự động `UTHWH/POS/00001` giảm tồn `UTH-DRINK-04` đúng `-3`. | Hỗ trợ Inventory nâng cao (Barcode app mobile, quét mã vạch chuyên dụng). | **Community đáp ứng đầy đủ** quản lý tồn kho & xuất kho POS của căn tin. |
| **4. Bảng giá ưu đãi sinh viên (`product.pricelist`)** | **ĐẠT 100%:** Đã kiểm chứng `KAN-152` (`UD-01..UD-05`): bật `use_pricelist`, giảm 10% theo ngưỡng số lượng & thời hạn hiệu lực, không ghi đè `list_price` gốc, chặn thu ngân sửa bảng giá (`AccessError`). | Hỗ trợ thêm bộ Loyalty/Gift Card/eWallet nâng cao và giao diện cấu hình trực quan hơn. | **Community đáp ứng đủ** chính sách giá ưu đãi sinh viên MVP qua `product.pricelist`. |
| **5. Thanh toán (Tiền mặt & Chuyển khoản/QR)** | **ĐẠT phạm vi MVP:** Tiền mặt + Chuyển khoản mô phỏng xác nhận thủ công (`type = bank`, không cộng vào két tiền mặt). Tích hợp cổng ngân hàng/MoMo tự động cần module tùy chỉnh. | Có sẵn nhiều connector thanh toán quốc tế (Stripe, Adyen...); cổng Việt Nam (VietQR/MoMo/VNPay) vẫn cần module ngoài/tùy chỉnh. | **Tương đương ở thị trường Việt Nam** (cả hai đều cần tích hợp VietQR riêng khi lên phase 2). |
| **6. Báo cáo doanh thu & đối soát** | **ĐẠT 100%:** Đã kiểm chứng `KAN-151` & `KAN-153`: 4 phiên / 36 đơn = `1.387.000 VND` khớp tuyệt đối `0` sai lệch giữa `pos.order`, `pos.order.line`, `pos.payment`, `report.pos.order` (Pivot/Graph chuẩn). | Có thêm Odoo Studio, Spreadsheet Dashboard nâng cao và Accounting Full (báo cáo kế toán chuẩn hóa sẵn). | **Community đủ cho MVP** (Pivot/Graph + xuất CSV); chỉ cần cân nhắc mở rộng khi cần kế toán tài chính chuyên sâu. |
| **7. Tùy biến module riêng (`canteen_management`) & phân quyền** | **ĐẠT 100%:** Toàn quyền phát triển addon `canteen_management` (đặt cơm trước, KDS, QR/PIN, ACL `ir.access.csv` Odoo 20), đã kiểm chứng chặt phân quyền Thu ngân vs. Quản lý (`AccessError`). | Bản Odoo Online (SaaS Education) **không cho cài custom Python addons**; chỉ Odoo.sh hoặc tự host Enterprise trả phí mới cài được custom module. | **Community bắt buộc phải chọn** vì dự án có custom module `canteen_management`. |

## 3. Kết luận & khuyến nghị chốt phương án

- **Quyết định khuyến nghị:** **Tiếp tục sử dụng Odoo Community 20.0 (Self-hosted Docker/PostgreSQL)** làm nền tảng chính thức cho toàn bộ giai đoạn **MVP và vận hành thực tế UTH Canteen ERP**.
- **3 lý do kỹ thuật then chốt:**
  1. Đã có **100% bằng chứng thực nghiệm VND** cho toàn bộ nghiệp vụ POS, tồn kho, ưu đãi sinh viên, phân quyền và đối soát báo cáo trên Community 20.0.
  2. Hệ thống có phân hệ tùy biến riêng `addons/canteen_management/` (đặt suất ăn trước + KDS + chống overbooking) — Odoo Enterprise Education Online (SaaS) không hỗ trợ cài mã Python tùy chỉnh.
  3. Không phát sinh chi phí bản quyền theo user/năm và đảm bảo chủ quyền dữ liệu nội bộ nhà trường.
- **Lộ trình mở rộng Phase 2 (nếu trường yêu cầu):** Tích hợp webhook VietQR/ngân hàng và báo cáo kế toán mở rộng ngay trên nền Community 20.0 mà không cần chuyển sang Enterprise trả phí.
- **Script xác minh chỉ số Community 20.0:** `functional/pos_reporting/kan155-community-evidence-check.py`.

## 4. Phiếu chờ TV1 review

| Nội dung cần TV1 (`@thangvn0987`) duyệt | Trạng thái |
| --- | --- |
| Bảng so sánh Odoo Community 20.0 vs. Enterprise Education có bằng chứng thực nghiệm | Chờ TV1 review |
| Khuyến nghị chốt nền tảng Odoo Community 20.0 cho MVP và lộ trình Phase 2 | Chờ TV1 review |
