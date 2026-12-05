# Quay demo, phản hồi và sign-off

Shot list theo thứ tự demo-plan.md. Mở đầu giới thiệu UTH Canteen và revision test. Thuyết minh mỗi bước theo thao tác, trạng thái và kết quả nhìn thấy. Kết thúc bằng các giới hạn đã xác minh. Dùng bản ghi màn hình thật sau dry run, tắt thông báo, che thông tin nhạy cảm, tránh hiển thị mật khẩu và tài khoản thật. Kiểm tra âm thanh và hình trước khi lưu file local. Chưa có video hay link.

Dry run: NOT RUN, chờ addon, booking, ACL và UAT. Known issues: Odoo 20 security load fail, slot workflow guard đang chờ TV4, các phần booking chưa tích hợp. Ghi từng bước Actual / Duration / Issue / Recovery sau khi chạy.

Feedback: Người xem ___ | Ngày ___ | Module ___ | Nghiệp vụ ___ | UI ___ | Security ___ | Issues ___ | Đề xuất ___ | Quyết định ___.

Final acceptance: PENDING SIGN-OFF. TV1 review tài liệu và nhóm xác nhận phân công, kết quả demo cùng phản hồi.


---

## Cập nhật kiểm chứng kỹ thuật Dry-run (05/12/2026)

* **Trạng thái kỹ thuật:** Đã hoàn tất tích hợp trên `main` (`8ef78ab` + bản vá view/restore local); đã chạy diễn tập kỹ thuật trực tiếp trên DB sạch `uth_canteen_demo` (`--with-demo`) với toàn bộ luồng:
  1. `admin`: Kiểm tra `res.partner` (tab UTH Canteen), `pos.order` (`Fulfillment Type`, `Service State`), mở phiên `UTH Canteen Demo`, tạo & theo dõi đơn QR (`/canteen/qr/<token>` → `/canteen/order/<token>`), điều phối KDS (`/canteen/kitchen`), báo hết món (`/canteen/kitchen/stock`), kiểm tra `Meal Slots` (3 ca) & `Meal Bookings` (5 phiếu).
  2. `cashier@uth.edu.vn`: Xác nhận xem được danh sách `Meal Bookings` đã xác nhận và truy cập `Kitchen Display`.
  3. `kitchen@uth.edu.vn`: Xác nhận xem được `Meal Slots` (read-only), `Kitchen Display` và `/canteen/kitchen/stock`.
  4. Backup & Clean Restore: Gói `KAN-191-demo-backup.zip` (`SHA-256: 6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`) phục hồi thành công sang `uth_canteen_accept` (`HTTP 200`).
* **Trạng thái Video Demo & Phản hồi người xem:** **PENDING HUMAN ACTION** — Chờ TV5 (`@AnhPhu2306`) quay video demo màn hình thật, điền link video và thu thập dòng Feedback + Sign-off chính thức.
