# Phát hành và kiểm tra bàn giao UTH Canteen ERP

## Cài đặt và dữ liệu mẫu

Đồng bộ thông tin PostgreSQL trong .env và config/odoo.conf, sau đó chạy docker compose up -d. Tạo cơ sở dữ liệu Việt Nam với odoo db init --country VN và cài canteen_management. Để trình diễn, khôi phục gói KAN-191 đi kèm vào một cơ sở dữ liệu mới. Gói chứa dữ liệu mô phỏng và được dùng trong môi trường phát triển riêng. Đổi thông tin xác thực mặc định trước khi cho người khác truy cập.

## Sao lưu và khôi phục

Tạm dừng ghi dữ liệu vào CSDL trong lúc chụp cả SQL và filestore. Chuyển giao tệp sao lưu ngoài Git.

~~~powershell
powershell -ExecutionPolicy Bypass -File scripts/backup_db.ps1 -DatabaseName uth_canteen_demo
powershell -ExecutionPolicy Bypass -File scripts/restore_db.ps1 -BackupFile .\backups\KAN-191-demo-backup.zip -VerifyOnly
powershell -ExecutionPolicy Bypass -File scripts/restore_db.ps1 -BackupFile .\backups\KAN-191-demo-backup.zip -TargetDb uth_canteen_accept
~~~

~~~bash
./scripts/backup_db.sh uth_canteen_demo
./scripts/restore_db.sh backups/KAN-191-demo-backup.zip --verify-only
./scripts/restore_db.sh backups/KAN-191-demo-backup.zip uth_canteen_accept
~~~

Đặt ZIP và SHA-256 cùng thư mục. Restore kiểm tra gói và yêu cầu một DB chưa tồn tại. PostgreSQL nạp vào CSDL tạm và đổi sang tên đích sau khi kiểm tra thành công. Khi nạp lỗi, script dừng và dọn CSDL tạm. Sau khi hoàn tất, mở /web/login?db=uth_canteen_accept và đăng nhập để xác nhận Odoo đọc được registry và dữ liệu. Chế độ verify-only chỉ kiểm tra checksum, manifest và DDL. Gói uth_canteen_db_v1.0.0_mvp.zip trong lịch sử là mẫu SQL thiếu schema Odoo.

## Kiểm tra theo vai trò

| Vai trò | Thao tác nghiệm thu |
| --- | --- |
| Quản lý | Tạo ca ăn, mở ca, tạo phiếu đặt và hủy phiếu hợp lệ. |
| Thu ngân | Mở phiên POS, xem và phục vụ phiếu đã xác nhận trong ca active đang mở hoặc đầy. Dùng Kitchen Display để giao đơn đã nấu. |
| Bếp | Xem ca đang phục vụ, mở Kitchen Display, chuyển đơn từ Chờ nấu sang Đang nấu rồi Sẵn sàng giao. Báo hết món và mở bán lại. |
| Người đặt suất | Chỉ đọc phiếu của chính mình. Thử vượt sức chứa, đặt trùng, quá ba suất và hủy sát giờ. |
| Khách QR | Quét QR bàn hoặc quầy, gửi giỏ, thử lại cùng mã yêu cầu, rồi theo dõi trạng thái. Đơn mang đi không gắn bàn. |

Kitchen Display dùng hàng đợi theo công ty được cấp quyền và làm mới sau 5 giây. Bật chuông trên thiết bị bếp để âm thanh hoạt động sau tương tác đầu tiên. Trang theo dõi khách dùng token riêng và làm mới sau 8 giây. Việc thu tiền, xuất hóa đơn và đóng phiên thực hiện qua POS chuẩn.

## Kiểm tra trước khi phát hành

1. Chạy test tích hợp, kiểm toán release và kiểm toán bàn giao theo README. Đặt CANTEEN_RELEASE_ARCHIVE tới ZIP thực tế.
2. Chạy test canteen_management rồi khôi phục thật trên Odoo 20 với PostgreSQL 16.
3. Thử hai QR trên điện thoại chung mạng, hai tài khoản nhân viên và thao tác thanh toán/chốt phiên trên POS đích.
4. Ghi commit, phiên bản Odoo, checksum, kết quả kiểm tra và mời owner review thay đổi liên vùng trước khi merge.
