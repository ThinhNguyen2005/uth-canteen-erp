# Quay demo, phản hồi và sign-off

Shot list theo thứ tự demo-plan.md. Mở đầu giới thiệu UTH Canteen và revision test. Thuyết minh mỗi bước theo thao tác, trạng thái và kết quả nhìn thấy. Kết thúc bằng các giới hạn đã xác minh. Dùng bản ghi màn hình thật sau dry run, tắt thông báo, che thông tin nhạy cảm, tránh hiển thị mật khẩu và tài khoản thật. Kiểm tra âm thanh và hình trước khi lưu file local. Chưa có video hay link.

**KAN-122 / KAN-180 · PENDING DEMO.** Database mục tiêu `uth_canteen_demo`, source tham chiếu `develop@cba2814df8e28bd4c0ffb063b5931691158c0a08`. #41/#42/#43 và #62 đã vào develop. Grant có trong source, quyền tài khoản demo và workflow cần xác minh trên DB mục tiêu.

| Shot | Phần trình bày | Bằng chứng cần ghi |
|---|---|---|
| 1 | Giới thiệu dự án, revision và đăng nhập | Màn hình chào, app và role |
| 2 | Purchase/Inventory | PO, receipt, số lượng tồn trước/sau |
| 3 | POS | Đơn bán, thanh toán test và trạng thái |
| 4 | Meal Slot | List/Form/Search, mở ca, capacity |
| 5 | Booking | Tạo, Confirm, Serve và Cancel một phiếu khác, so sánh count |
| 6 | Validation, quyền, QR và KDS | Slot Full/Closed, kiểm tra theo role sau reload, QR đặt món, KDS Chờ nấu → Đang nấu → Sẵn sàng giao → Đã giao món và báo hết món |
| 7 | Reporting và tổng kết | Bộ lọc ngày và số liệu khớp, giới hạn còn lại |

Lịch sử chuẩn bị phiên. Bản QA 13 nội dung và kết quả playback được cập nhật ở cuối tài liệu. Feedback của nhóm còn chờ. Người trình bày, ngày quay, thời lượng, video gốc, link chia sẻ và lỗi phát sinh: chờ ghi. Ghi từng bước Actual / Duration / Issue / Recovery. TV5 điều phối shot Booking/Slot, TV2 phụ trách Purchase/Inventory, TV3 POS, TV1 Reporting theo phân công được xác nhận. Chỉ dùng dữ liệu demo và che thông tin đăng nhập.

Chuẩn bị tự động đã xác minh registry và quyền đọc qua RPC trên DB mục tiêu. Ba Slot và năm Booking giả lập sẵn sàng để diễn tập. Các bước POS, tồn kho, báo cáo và quay vẫn cần người phụ trách thực hiện và ghi actual.

Preflight được ghi riêng theo database. DB khởi tạo bằng `--with-demo` có POS UTH và phương thức thanh toán mặc định. Cấu hình sẵn là bước chuẩn bị. Phiên quay cần ghi mã PO xác nhận, Receipt hoàn tất, POS order đã thanh toán và báo cáo đối chiếu của đúng bộ giao dịch.

**Preflight TV5 ngày 06/12/2026.** DB cô lập `uth_pr64_qa_d1c8fdce`, source `develop@cba2814`, Odoo 20.0-20261123, PostgreSQL 16.14. POS `UTH Canteen Demo` có 1 phương thức thanh toán được gắn và tiền tệ USD. Toàn DB seed có 5 PO xác nhận, 1 phiếu nhập hoàn tất và 12 POS order đã thanh toán. Trong bản restore chính thức, toàn DB có 12 POS order Done và 5 Draft. Riêng cấu hình UTH dùng USD, có 0 order đã thanh toán. Dùng mã cấu hình và mã chứng từ để truy vết luồng trình diễn VND với TV2/TV3. TV1 xác nhận báo cáo cùng bộ chứng từ. Bản ghi có tiếng và phản hồi của buổi nghiệm thu vẫn chờ thực hiện.

| Owner | Điều kiện để chạy shot | Evidence cần ghi |
|---|---|---|
| TV2 | Chọn nhà cung cấp và sản phẩm lưu kho demo, tạo PO, xác nhận và hoàn tất Receipt. | PO và Receipt, số tồn trước/sau. |
| TV3 | Xác minh POS VND, phương thức thanh toán test và sản phẩm bán, mở phiên, thanh toán một order. | Phiên và số đơn, thanh toán, trạng thái. |
| TV1 | Xác nhận tài khoản xem báo cáo và bộ lọc ngày/múi giờ; dùng order/receipt thực tế cùng phiên demo. | Kết quả report đối chiếu với chứng từ. |
| TV4 | Xác nhận các ca biên, trạng thái, role và behavior Cancel đã thống nhất trước khi diễn. | Contract áp dụng và lỗi backend nếu có. |
| TV5 | Chạy checklist Booking/Slot với role, thu ảnh và hỗ trợ dry run. | Actual theo shot, link video sau playback và phản hồi của người xem. |

Bản ghi kỹ thuật từng phần gồm UI, RBAC, Booking và walkthrough chứng từ VND trong sandbox TV5. Phiên quay chung cần một bản ghi màn hình có tiếng, thực thi đủ 7 shot, che thông tin đăng nhập và kiểm tra toàn bộ playback trước khi chia sẻ.

Feedback: Người xem ___ | Ngày ___ | Module ___ | Nghiệp vụ ___ | UI ___ | Security ___ | Issues ___ | Đề xuất ___ | Quyết định ___.

Final acceptance: PENDING SIGN-OFF. TV1 review tài liệu và nhóm xác nhận phân công, kết quả demo cùng phản hồi.


---

## Cập nhật kiểm chứng kỹ thuật Dry-run (05/12/2026)

* **Trạng thái kỹ thuật:** Đã hoàn tất tích hợp trên `main` (`8ef78ab` + bản vá view/restore local); đã chạy diễn tập kỹ thuật trực tiếp trên DB sạch `uth_canteen_demo` (`--with-demo`) với toàn bộ luồng:
  1. `admin`: Kiểm tra `res.partner` (tab UTH Canteen), `pos.order` (`Fulfillment Type`, `Service State`), mở phiên `UTH Canteen Demo`, tạo & theo dõi đơn QR (`/canteen/qr/<token>` → `/canteen/order/<token>`), điều phối KDS (`/canteen/kitchen`), báo hết món (`/canteen/kitchen/stock`), kiểm tra `Meal Slots` (3 ca) & `Meal Bookings` (5 phiếu).
  2. `cashier@uth.edu.vn`: Xác nhận xem được danh sách `Meal Bookings` đã xác nhận và truy cập `Kitchen Display`.
  3. `kitchen@uth.edu.vn`: Xác nhận xem được `Meal Slots` (read-only), `Kitchen Display` và `/canteen/kitchen/stock`.
  4. Backup & Clean Restore: Gói `KAN-191-demo-backup.zip` (`SHA-256: 6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`) phục hồi thành công sang `uth_canteen_accept` (`HTTP 200`).
* **Trạng thái Video Demo & Phản hồi người xem:** **PENDING HUMAN ACTION** — Bản QA đã công bố ở mục cập nhật 06/12. TV5 thu feedback và sign-off của người xem.

## Bản quay kỹ thuật 06/12/2026

Playwright Edge ghi thao tác thực tế trên `uth_kan180_vnd_aebddfee`, bản sao VND có sao lưu và filestore, source `bed7e9c`. PO P00002 và Receipt QAVN/IN/00002 được xác nhận trên UI, tồn kho 3 → 8. Đã ghi Meal Slot, Student tạo Booking, Confirm/Serve/Cancel, QR, bốn trạng thái KDS, báo hết món và Internal HTTP 403.

Bản dựng kỹ thuật `KAN-180-UTH-CANTEEN-E2E-TECHNICAL-PARTIAL.mp4` có tiếng Việt tổng hợp offline Microsoft An. Native POS mở phiên nhưng xác thực tiền mặt gặp `TV5-POS-01`, giao dịch chưa ghi sổ. Cảnh đối soát cho thấy chứng từ mẫu của phiên đã đóng: 40.000 VND tiền mặt, 36.000 VND chuyển khoản mô phỏng. Không tính các chứng từ mẫu là thanh toán của lượt quay mới. Pivot đã retest PASS cho `TV5-REPORT-01`. Dùng bộ lọc Invoiced và bỏ Not Cancelled để xem 76.000 VND của chứng từ mẫu đã lập hóa đơn. Lần quay chưa xác thực được thanh toán mới.

KAN-180 chờ fix/retest POS, video cuối đủ phạm vi, phản hồi và quyết định của nhóm. Hồ sơ evidence lưu file MP4, checksum, log và ảnh. Reviewer không cần đưa file video hoặc backup database vào Git.

## Retest POS E2E trên PR #68 (06/12/2026 ICT)

Source Odoo: `dce96cf0288e27cd30837ec4cf4832a3d40ed7eb`. Database VND cách ly `uth_kan180_pr68_2e0b82ae` được sao lưu trước khi chạy và upgrade exit 0. PR #68 vẫn mở. Đây là kết quả của candidate TV4, chờ review và hậu kiểm trên develop sau merge.

| Shot | Kết quả đã xác minh | Bằng chứng trong gói TV5 |
|---|---|---|
| 01 | Manager đăng nhập và mở Odoo 20 | Ảnh PR68-01-manager |
| 02 | Odoo xác nhận PO P00003 qua giao diện | Ảnh PR68-02-po-confirmed |
| 03 | Receipt QAVN/IN/00003 Done, tồn tăng 8 → 13 | Ảnh PR68-03-receipt-done |
| 04 | Cashier mở phiên VND; số đầu ca cuối ghi 240.000 VND | Ảnh PR68-04-opening-cash, log verified-cash |
| 05 | Native POS ghi 40.000 tiền mặt và 36.000 chuyển khoản mô phỏng. Giá Student 10%; hai hóa đơn đã ghi sổ. | Ảnh PR68-05-student-price, payment, receipt. Ledger INV/2026/00007–00008. |
| 06 | Hai đơn cuối trừ đúng hai đơn vị, tồn 9 → 7 | Ảnh PR68-06-inventory-before-close và ledger |
| 07 | Phiên 00005 Closed. 240.000 đầu ca + 40.000 thu tiền mặt = 280.000 kiểm đếm, chênh lệch 0. | Ảnh PR68-07-cash-reconcile và ledger |
| 08 | Orders Analysis lọc Invoiced, nhóm Per session, dòng 00005 hiện 76.000 VND | Ảnh PR68-08-pivot-invoiced |
| 09 | Tổng native POS, Payment, hai hóa đơn và Pivot khớp 76.000 VND | Ảnh PR68-09-session-closed và ledger |

Các phiên QA trước giữ nguyên chứng từ. Phiên đầu reset bảng giá nếu chọn khách sau khi đặt Student. Phiên kế tiếp ghi đúng giỏ hàng nhưng nhập số kiểm đếm không tính tiền đầu ca kế thừa. Phiên 00005 đã sửa thứ tự thao tác và đối chiếu tiền đầu ca trước khi đóng.

Video `video/final/KAN-180-UTH-CANTEEN-FINAL-E2E-DEMO.mp4` trong gói evidence đã quay đủ 9 shot kỹ thuật bằng Edge, có tiếng Việt tổng hợp offline. Bản trước và các clip QA chưa đạt được lưu làm bổ trợ. Feedback và sign-off của người xem vẫn chờ. Kết quả candidate không tự đóng Jira.

## Bản QA đầy đủ · 06/12/2026 ICT

Video QA ghi thao tác Odoo 20 thực tế ở PR #68 `dce96cf0288e27cd30837ec4cf4832a3d40ed7eb`, database `uth_kan180_pr68_2e0b82ae`. Đăng nhập Manager với ô nhập được che, Purchase, Receipt/Inventory, POS VND, tiền mặt và chuyển khoản mô phỏng, Meal Slots, Booking Confirm/Serve/Cancel, QR, bốn trạng thái KDS, báo hết món, Internal bị từ chối, đóng phiên/đối soát và Reporting. Hai khoản thu 40.000 và 36.000 VND thuộc phiên POS `00005`, Pivot 76.000 VND, két chênh lệch 0. Đơn QR dùng một quầy riêng trong cùng DB QA. Video có thuyết minh tiếng Việt offline, FFmpeg giải mã đến hết, Edge phát đến hết và file tải từ GitHub khớp SHA-256 `f725b27d94adf5e3c07bd46d5079d03fa2089aa1a63e8a68ccbaadbf39ef2d5a`. [GitHub QA prerelease](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/tag/tv5-kan122-qa-20261206) · [Tải MP4](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/download/tv5-kan122-qa-20261206/KAN-180-UTH-CANTEEN-QA-FULL.mp4).

KAN-179 PENDING HUMAN ACTION. Bảy ca Edge đã xác minh cho mục đích kỹ thuật. Actual nghiệp vụ, tester và chữ ký chỉ ghi khi người kiểm thử thực hiện và xác nhận. KAN-180 chờ feedback và xác nhận của nhóm. TV5-POS-01 chờ review PR #68 và hậu kiểm trên develop sau merge.
