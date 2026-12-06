# KAN-156 — Hướng dẫn Khôi phục Backup & Tái tạo DB Community VND (`uth_kan151_152_test_20261126`)

> Tài liệu phục vụ **TV5 (`@AnhPhu2306`)** và **TV1 (`@thangvn0987`)** tái kiểm độc lập toàn bộ bộ script POS & Reporting (`KAN-152`, `KAN-155`, `KAN-156`) trên Odoo Community 20.0 sử dụng tiền tệ `VND`.

## 1. Thông tin bản Backup DB Community VND (chia sẻ ngoài Git)

- **Tên tệp backup:** `uth_kan151_152_vnd_20261206.dump` (định dạng PostgreSQL Custom Format `-Fc`, không commit vào Git theo chính sách dung lượng/bảo mật repo).
- **Dung lượng:** `5,695,546 bytes` (~`5.43 MiB`).
- **SHA-256:** `137671e8a2a1dbe8165bbf0e25a50879490a61fec42dcb8545f6a769422155f8`
- **Tên DB nguồn:** `uth_kan151_152_test_20261126` (công ty `KAN147 Test VND`, tiền tệ `VND`, cài sẵn `point_of_sale`, `stock`, `pos_stock`, `canteen_management`).
- **Nội dung phiên kiểm chứng đã có sẵn trong bản dump:**
  - Phiên lịch sử **Session #35** (`UTH Canteen - Main Counter/00033`): giữ nguyên lịch sử để đối chiếu nguồn gốc dòng `Cash correction 165.000 VND` (`500.000 - 335.000` chênh lệch tiền mặt đầu ca).
  - Phiên sạch mới **Session #38** (`UTH Canteen - Main Counter/00035`, ngày `06/12/2026`): mở ca khớp đúng số dư chuyển kỳ `556.000 VND`, 4 đơn `[142, 143, 144, 145]` = `141.000 VND` (`56.000` Tiền mặt + `85.000` Chuyển khoản mô phỏng), phiếu xuất kho `UTHWH/POS/00004` (`done`, trừ `UTH-DRINK-04` từ `45 -> 43`), đóng ca `612.000 VND`, **0 chênh lệch két, 0 dòng `Cash correction`**.
- **Kênh chia sẻ tệp `.dump`:** Đã đính kèm trực tiếp lên ticket Jira [KAN-156](https://nguyenthinhk52005.atlassian.net/browse/KAN-156) (`attachment #10053`, `uth_kan151_152_vnd_20261206.dump`) để TV1 & TV5 tải trực tiếp và tái kiểm độc lập.

## 2. Cách 1: Khôi phục nhanh từ tệp `.dump` (khuyến nghị cho TV1/TV5 tái kiểm độc lập)

### Bước 1: Kiểm tra toàn vẹn SHA-256
```powershell
Get-FileHash .\backups\uth_kan151_152_vnd_20261206.dump -Algorithm SHA256
# Kết quả phải khớp: 137671E8A2A1DBE8165BBF0E25A50879490A61FEC42DCB8545F6A769422155F8
```

### Bước 2: Tạo DB trống và phục hồi bằng `pg_restore`
- **Nếu dùng Docker Compose (`postgres:16` / `postgres:18`):**
```powershell
docker cp .\backups\uth_kan151_152_vnd_20261206.dump <pg_container>:/tmp/uth_vnd.dump
docker exec -u postgres <pg_container> createdb -O odoo uth_kan151_152_test_20261126
docker exec -u postgres <pg_container> pg_restore --no-owner --role=odoo -d uth_kan151_152_test_20261126 /tmp/uth_vnd.dump
```
- **Nếu dùng PostgreSQL cài trực tiếp trên Windows:**
```powershell
createdb -h 127.0.0.1 -p 5434 -U postgres -O odoo uth_kan151_152_test_20261126
pg_restore -h 127.0.0.1 -p 5434 -U postgres --no-owner --role=odoo -d uth_kan151_152_test_20261126 .\backups\uth_kan151_152_vnd_20261206.dump
```

### Bước 3: Chạy độc lập 3 script xác minh (`exit code = 0`)
- **Nếu chạy trên Docker Compose:**
```powershell
Get-Content functional/pos_reporting/kan155-community-evidence-check.py | docker exec -i <odoo_container> odoo shell -d uth_kan151_152_test_20261126 --no-http
Get-Content functional/pos_reporting/kan152-vnd-pricelist-regression.py | docker exec -i <odoo_container> odoo shell -d uth_kan151_152_test_20261126 --no-http
Get-Content functional/pos_reporting/kan156-vnd-demo-smoke.py | docker exec -i <odoo_container> odoo shell -d uth_kan151_152_test_20261126 --no-http
```
- **Nếu chạy trực tiếp trên Windows (kèm file cấu hình `-c <odoo.conf>` trỏ cổng PostgreSQL `5434`):**
```powershell
Get-Content functional/pos_reporting/kan155-community-evidence-check.py | odoo-bin shell -c <odoo.conf> -d uth_kan151_152_test_20261126 --no-http
Get-Content functional/pos_reporting/kan152-vnd-pricelist-regression.py | odoo-bin shell -c <odoo.conf> -d uth_kan151_152_test_20261126 --no-http
Get-Content functional/pos_reporting/kan156-vnd-demo-smoke.py | odoo-bin shell -c <odoo.conf> -d uth_kan151_152_test_20261126 --no-http
```

## 3. Cách 2: Tái tạo sạch từ đầu trên DB Odoo Community 20.0 mới (không cần file `.dump`)

Nếu muốn dựng lại toàn bộ kịch bản POS VND trên một DB Community 20.0 trắng:
1. Tạo công ty `KAN147 Test VND` với tiền tệ `VND` (`res.currency` = `VND`), bật phân hệ `point_of_sale`, `stock`, `pos_stock`.
2. Import danh mục 20 SKU dùng chung từ [kan147-bang-gia-tham-khao.csv](kan147-bang-gia-tham-khao.csv) và cấu hình 5 nhóm POS (`Cơm`, `Bún/Phở`, `Đồ uống`, `Ăn vặt`, `Thức ăn nhanh`), đặt `UTH-DRINK-04` (`is_storable=True`, tồn đầu `>= 10`).
3. Tạo quầy `UTH Canteen - Main Counter` gắn 2 phương thức thanh toán (`Tiền mặt (UTH Main Counter)` loại `cash`, `Chuyển khoản mô phỏng (UTH Main Counter)` loại `bank`) và bật `use_pricelist` với 2 bảng giá (`Bảng giá niêm yết UTH (VND)` và `Ưu đãi sinh viên UTH 10% (VND)` giảm 10%).
4. Khi mở phiên POS (`DM-01`), **nhập đúng số dư tiền mặt chuyển kỳ** (`cfg._get_opening_balance()`) để hệ thống không tự sinh bút toán `Cash correction`, sau đó thực hiện đủ 4 đơn `DM-02..DM-05` (`141.000 VND`) và đóng phiên với tiền mặt thực đếm = `đầu ca + 56.000 VND` (`chênh lệch = 0`).
