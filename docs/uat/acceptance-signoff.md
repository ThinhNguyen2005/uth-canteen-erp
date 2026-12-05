# UAT summary, retest và xác nhận

Human UAT chưa diễn ra. Không có tester, ngày chạy, kết quả nghiệp vụ hoặc quyết định nghiệm thu. TV5 xác nhận readiness sau khi chạy lại ERP-55/56. TV5-02 đã retest đạt trong fixture ở ed18146. TV1/TV5 còn xử lý TV5-01. Retest phải ghi fix SHA, expected/actual, regression và evidence trước khi đóng finding. Người nghiệp vụ điền họ tên, ngày, phạm vi đã chạy, kết quả và quyết định. TV1 review tài liệu.

---

## Kiểm thử kỹ thuật tiền UAT (Technical Dry-run — 05/12/2026)

* **Môi trường kiểm chứng:** Nhánh `feature/ERP-59-final-views-restore-report` (Docker Odoo `20.0-20261123` + PostgreSQL `16.16`; DB sạch `uth_canteen_demo` cài kèm `--with-demo`).
* **Kết quả kiểm thử kỹ thuật (PASS 100%):**
  * Odoo Unit Tests (`docker compose exec -T odoo /entrypoint.sh odoo -d uth_canteen_demo --test-tags /canteen_management --stop-after-init --no-http`): **16/16 ca test addon PASS** (`7` `TestBookingContract` + `4` `TestMealSlotContract` + `5` `TestBookingRoleScope`; tổng cộng `18` post-tests gồm 2 kiểm tra JS gốc của `web`, `0 failed, 0 error(s)`, exit `0`).
  * Automated Suites (với `CANTEEN_RELEASE_ARCHIVE=.\backups\KAN-191-demo-backup.zip`): `test_db_archive.py` **2/2 PASS**, `test_integration_suite.py` **29/29 PASS**, `verify_release_mvp.py` **18/18 PASS**, `verify_handover_suite.py` **15/15 PASS**.
  * Live Browser E2E trên `uth_canteen_demo`:
    * `admin`: hiển thị tab **UTH Canteen** trên `res.partner`, cột `Fulfillment Type`/`Service State` trên `pos.order`, mở phiên POS `UTH Canteen Demo`, tải QR PNG `/canteen/qr-code/<token>`, đặt đơn QR `/canteen/qr/<token>` (`260-6-000001`), điều phối KDS `/canteen/kitchen` (`Chờ nấu` → `Đang nấu` → `Sẵn sàng giao` → `Đã giao món`), bật/tắt báo hết món `/canteen/kitchen/stock`, xem 3 ca ăn & 5 phiếu mẫu.
    * `cashier@uth.edu.vn`: thấy đầy đủ các phiếu đặt xác nhận trong `Meal Bookings` và mở được `Kitchen Display`.
    * `kitchen@uth.edu.vn`: truy cập được `Meal Slots` (chỉ đọc), `Kitchen Display` và `/canteen/kitchen/stock`.
  * Clean Restore Test: `KAN-191-demo-backup.zip` (SHA-256 `6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`) phục hồi sạch vào `uth_canteen_accept` (`3` slots, `5` bookings, `/web/login?db=uth_canteen_accept` HTTP `200`).
* **Trạng thái Human UAT Sign-off:** **PENDING HUMAN ACTION** — Chờ TV5 (`@AnhPhu2306`) cùng đại diện nghiệp vụ chạy UAT trực tiếp, điền tên người kiểm thử, ngày chạy và quyết định nghiệm thu cuối cùng.
