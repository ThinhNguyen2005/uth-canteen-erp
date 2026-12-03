# Database và checklist dry run — ERP-58

Dùng database demo riêng trong project uth-canteen-erp. Ghi revision, image, timezone và tên database vào phiếu chạy. Cài addon theo hướng dẫn repository sau khi dependency được merge. Chuẩn bị sản phẩm, nhà cung cấp, kho/receipt, POS config/phương thức thanh toán, ca còn chỗ và ca đầy, hai người đặt và một phiếu confirmed. Dùng dữ liệu giả lập và giữ credential ngoài tài liệu.

| Giai đoạn | Tài khoản chuẩn bị | Kiểm tra trước khi quay |
|---|---|---|
| Purchase → Inventory | Purchaser và người nhận hàng | PO có product và supplier, receipt xác nhận được, tồn kho đối chiếu được |
| POS | Cashier POS | Phiên mở được, sản phẩm bán được, có phương thức thanh toán thử |
| Slot → Booking | Manager, Booking User, Cashier | Ca draft/open/full, phiếu đúng giờ, role theo ma trận duyệt |
| Security → Reporting | Tài khoản giới hạn và người xem báo cáo | Dùng fixture khác owner, báo cáo thuộc revision đã tích hợp |

Dry run theo demo-plan.md. Ghi thời lượng, actual và link ảnh theo từng bước. Nếu một bước bị lỗi, giữ bằng chứng, dùng fixture dự phòng rồi ghi rõ bước nào được bỏ hoặc chạy lại. Giữ Pending Demo khi chưa chạy. Chỉ quay khi kịch bản đã kiểm tra; ẩn thông tin tài khoản, thông báo và dữ liệu cá nhân. Chỉ ghi link video, feedback và acceptance khi thực sự có.
# Cập nhật chuẩn bị demo · 03/12/2026

**DRY RUN NOT RUN.** Cây audit đã cài và nâng cấp Odoo 20 trên database riêng. Menu/action và sáu view Booking/Slot nạp trong registry. Bằng chứng này dùng để chuẩn bị môi trường. Demo theo vai trò còn chờ grant và phạm vi bản ghi nghiệp vụ, người diễn và dữ liệu đã kiểm tra cho POS, tồn kho và reporting.

Trước buổi diễn, chốt SHA tích hợp, xác nhận quyền của từng tài khoản TV1–TV5 và chạy thử các bước POS, reporting, tồn kho, đặt suất, hủy và nhận món. Ghi màn hình và feedback sau khi thực sự diễn tập. Nếu một bước bị chặn, giữ log rồi dùng phương án phục hồi trong runbook.
