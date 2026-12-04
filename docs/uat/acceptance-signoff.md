# UAT summary, retest và xác nhận

**KAN-122 / KAN-179 · PENDING HUMAN UAT.** Database mục tiêu là `uth_canteen_demo`, Odoo Community 20.0. Source dùng để chuẩn bị nghiệm thu là `develop@c19254c0394316f92b723a36fb56a642c8ee52c0`. Khi chạy, ghi phiên bản và SHA của môi trường thực tế.

| ID | Role | Thao tác | Expected | Actual | Kết quả | Evidence |
|---|---|---|---|---|---|---|
| UAT-01 | Manager | Đăng nhập, List/Form/Search, tạo ca, Open/Close | View đúng, trạng thái và capacity đúng sau reload | — | NOT RUN | — |
| UAT-02 | Cashier | Tìm và Serve booking hợp lệ, thử lặp | Served, Note readonly, từ chối lặp, không đổi count | — | NOT RUN | — |
| UAT-03 | Booking User A/B | Tạo phiếu, kiểm tra dữ liệu theo ownership và menu | Chỉ truy cập dữ liệu cho phép theo phạm vi đã duyệt | — | NOT RUN | — |
| UAT-04 | Booking User, Manager | Thử ca đầy, Cancel quanh cutoff 29/30/31 phút và Slot Closed | Hành vi theo role và cutoff; lượt hủy hợp lệ hoàn đúng số suất | — | NOT RUN | — |
| UAT-05 | Manager, Booking User | Confirm Draft, thử quantity sai và booking trùng | Phiếu hợp lệ được xác nhận, ca lỗi không đổi capacity | — | NOT RUN | — |
| UAT-06 | Kitchen, Internal | Kiểm tra menu, scope, thao tác trái quyền | Chỉ xem hoặc thao tác theo quyền đã duyệt | — | NOT RUN | — |
| UAT-07 | Manager | Thử hạ capacity, archive ca còn Confirmed và sửa Note terminal | Backend từ chối theo contract, dữ liệu giữ nguyên | — | NOT RUN | — |

Tester thực tế, ngày chạy, phiên bản runtime, evidence, defect ID và retest còn để trống. Người kiểm thử ghi expected/actual, SHA sửa lỗi và kết quả hồi quy vào từng ca và defect register. TV5 điều phối, người dùng nghiệp vụ thao tác, TV1 xem bằng chứng và ghi quyết định. **Quyết định và người xác nhận: PENDING SIGN-OFF.**

Chuẩn bị tự động ngày 05/12/2026. Odoo 20.0-20261123 và PostgreSQL 16.14 trên DB mục tiêu đã chạy smoke test đọc Slot/Booking 12/12 cho sáu tài khoản riêng. Có ba Slot và năm Booking giả lập mang nhãn KAN-122 UAT. Smoke test và dữ liệu chuẩn bị chưa điền vào kết quả của các ca Human UAT.

Kiểm tra trước phiên xác nhận trang Odoo trả HTTP 200, đăng nhập tự động đạt 6/6 tài khoản. Dữ liệu nền vẫn có một ca Open, Full và Closed, cùng năm phiếu ở bốn trạng thái. Phiếu chạy KAN-122-UAT-DEMO-SESSION ghi thứ tự thao tác, ảnh cần thu và thông tin retest. **PENDING HUMAN ACTION** cho UAT-01 đến UAT-07. Actual, ảnh nghiệp vụ, tester và chữ ký chờ người thực hiện.

## Phiếu sign-off dành cho người thực hiện

Ghi tên tester và role thực tế, ngày giờ, DB, SHA và phiên bản Odoo. Với từng ca UAT-01 đến UAT-07, ghi Expected / Actual / PASS, FAIL hoặc BLOCKED / Screenshot / Defect ID / Retest. Tên ảnh nên có mã ca và role. Ca UAT-04 cần ghi kênh kiểm thử và giờ thực tế; owner Cancel trên form chỉ thực hiện khi giao diện và contract cho phép.

Tester ___ · Ngày giờ ___ · Số ca PASS ___ · FAIL ___ · BLOCKED ___ · Chưa chạy ___

Quyết định nghiệm thu ___ · Bằng chứng ___ · Người xác nhận ___ · Ngày xác nhận ___
