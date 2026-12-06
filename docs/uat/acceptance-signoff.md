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

## Kiểm định lại sau PR #63 (06/12/2026)

Trên `develop@cba2814`, DB riêng `uth_pr64_qa_d1c8fdce`, Odoo 20.0-20261123, PostgreSQL 16.14, fresh install và upgrade exit 0. Fresh install ghi 16 ca addon trong 18 post-tests. Upgrade ghi 16 ca, 0 lỗi. Archive unit 2/2 và Integration 29/29. Release MVP 13/18, Handover 13/15, cả hai exit 1 vì thiếu gói chính thức và checksum trong môi trường kiểm tra. Kết quả clean restore ngày 05/12 thuộc bằng chứng PR #63. TV5 sẽ đối chiếu độc lập sau khi nhận đúng gói.

### Kiểm định bổ sung với gói chính thức

TV5 kiểm thử tại `0bfb5944df57a9ef105e6d09becebb1e109f7728`. Gói `backup.zip` của GitHub Release `backup-file` có 33.735.862 bytes, SHA-256 `6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`. Verify-only và restore bằng script repo đều exit 0. DB độc lập `uth_kan122_official_7a575e19`, PostgreSQL 16.14, có 538 tệp filestore trong ZIP. Odoo login HTTP 200, addon đã cài, 3 Slot, 5 Booking và 12 POS order Done toàn DB. Release MVP 18/18. Handover 15/15 trên detached HEAD, còn 14/15 trên nhánh PR do TC-HO-15. TV1 xác nhận quy tắc tên nhánh.

Probe concurrency trên `uth_erp56_f220693c` đạt 5/5, exit 0. Hai backend PostgreSQL độc lập quan sát chờ khóa và kiểm tra trạng thái Booking, `booked_count` cùng invariant sau kết thúc giao dịch. Kiểm thử nghiệp vụ bổ sung trên `uth_pr64_qa_d1c8fdce` xác nhận cutoff chính xác 31/30/29 phút bằng đồng hồ cố định, quyền sở hữu, kiểm tra time/capacity và quyền kế thừa của Manager.

Edge retest trên cùng revision xác nhận Confirm bằng Manager, Serve bằng Cashier, Cancel Draft bằng Manager, Note readonly ở Served/Cancelled và state giữ đúng sau reload. Kiểm tra URL trực tiếp Booking khác chủ chuyển Student B về danh sách cá nhân, RPC đọc record trả AccessError. List/Search của Booking và Slot đạt filter, nhóm trạng thái và truy vấn rỗng. Manager cập nhật capacity và Open/Close Slot qua giao diện. Khi lưu capacity âm, Odoo hiển thị Validation Error và dữ liệu lưu giữ nguyên.

## Ca kiểm thử nghiệp vụ KAN-179

**PENDING HUMAN ACTION.** Database mục tiêu là `uth_canteen_demo`, Odoo Community 20.0. Source dùng để chuẩn bị nghiệm thu là `develop@cba2814df8e28bd4c0ffb063b5931691158c0a08`. Khi chạy, ghi phiên bản và SHA của môi trường thực tế.

| ID | Role | Thao tác | Expected | Actual | Kết quả | Evidence |
|---|---|---|---|---|---|---|
| UAT-01 | Manager | Đăng nhập, List/Form/Search, tạo ca, Open/Close | View đúng, trạng thái và capacity đúng sau reload | — | NOT RUN | — |
| UAT-02 | Cashier | Tìm và Serve booking hợp lệ, thử lặp | Served, Note readonly, từ chối lặp, không đổi count | — | NOT RUN | — |
| UAT-03 | Booking User A/B | Tạo phiếu, kiểm tra dữ liệu theo ownership và menu | Chỉ truy cập dữ liệu cho phép theo phạm vi đã duyệt | — | NOT RUN | — |
| UAT-04 | Booking User, Manager | Thử ca đầy, Cancel quanh cutoff 29/30/31 phút và Slot Closed | Manager hủy draft/confirmed. Chủ phiếu confirmed được hủy ở mốc 31/30 phút nếu ca chưa Closed. Mốc 29 phút hoặc ca Closed bị từ chối. Hủy hợp lệ hoàn sức chứa | — | NOT RUN | — |
| UAT-05 | Manager, Booking User | Confirm Draft, thử quantity sai và booking trùng | Phiếu hợp lệ được xác nhận, ca lỗi không đổi capacity | — | NOT RUN | — |
| UAT-06 | Kitchen, Internal | Kiểm tra menu, scope, thao tác trái quyền | Chỉ xem hoặc thao tác theo quyền đã duyệt | — | NOT RUN | — |
| UAT-07 | Manager | Thử hạ capacity, archive ca còn Confirmed và sửa Note terminal | Backend từ chối theo contract, dữ liệu giữ nguyên | — | NOT RUN | — |

Tester thực tế, ngày chạy, phiên bản runtime, evidence, defect ID và retest còn để trống. Người kiểm thử ghi expected/actual, SHA sửa lỗi và kết quả hồi quy vào từng ca và defect register. TV5 điều phối, người dùng nghiệp vụ thao tác, TV1 xem bằng chứng và ghi quyết định. **Quyết định và người xác nhận: PENDING SIGN-OFF.**

Chuẩn bị tự động ngày 05/12/2026. Odoo 20.0-20261123 và PostgreSQL 16.14 trên DB mục tiêu đã chạy smoke test đọc Slot/Booking 12/12 cho sáu tài khoản riêng. Có ba Slot và năm Booking giả lập mang nhãn KAN-122 UAT. Smoke test và dữ liệu chuẩn bị chưa điền vào kết quả của các ca Human UAT.

Kiểm tra trước phiên xác nhận trang Odoo trả HTTP 200, đăng nhập tự động đạt 6/6 tài khoản. Dữ liệu nền vẫn có một ca Open, Full và Closed, cùng năm phiếu ở bốn trạng thái. Phiếu chạy KAN-122-UAT-DEMO-SESSION ghi thứ tự thao tác, ảnh cần thu và thông tin retest. **PENDING HUMAN ACTION** cho UAT-01 đến UAT-07. Actual, ảnh nghiệp vụ, tester và chữ ký chờ người thực hiện.

## Kết quả Edge tự động ngày 06/12/2026

Đã sao lưu `uth_canteen_demo` trước khi thao tác và chỉ ghi trên bản sao `uth_kan180_uat_aebddfee`. Source `bed7e9c810babcf86f122f5d81043b1deeede29d`. UAT-01, 02, 03, 05, 06 và 07 đạt ở lượt đầu. UAT-04 ban đầu FAIL vì bản sao nạp XML cũ. Sau upgrade addon, UI hiện Cancel tại 1909 giây và 1850 giây, ẩn tại 1790 giây. Đây là kết quả theo phút thực đo. Kiểm tra ORM trước đó đo mốc chính xác 30 phút.

Trong phiên tự động riêng trên DB VND, trình duyệt đã gửi đơn QR, xử lý đủ bốn trạng thái KDS, bật báo hết món và xác minh Internal bị từ chối. POS thu tiền mặt qua giao diện hiện lỗi “Use the canteen order workflow” khi đồng bộ đơn. Đối soát cho thấy phiên mới chưa có thanh toán ghi sổ. `TV5-POS-01` chờ TV4/TV3. Pivot doanh thu đã retest PASS trên bản sao VND. Mặc định Not Cancelled hiện 116.000 VND vì có một phiếu Draft. Khi chỉ chọn Invoiced, Pivot hiện 76.000 VND của phiên mẫu trước đó.

Bảy ca trên là kiểm chứng kỹ thuật. Actual, tester, chữ ký và kết luận Human UAT do người nghiệp vụ điền sau khi trực tiếp thực hiện. Bản cài QA dành cho nghiệm thu cần được xác nhận revision trước phiên.

### Hậu kiểm candidate POS PR #68

Bảy ca Edge UAT-01 đến UAT-07 đã chạy lại và đạt trên đúng candidate `dce96cf`, DB `uth_kan180_pr68uat_b56f8b2a`. Bằng chứng mới có timestamp và ảnh từng ca. Checkout native đã retest PASS trên `dce96cf` với một phiên VND có hai khoản đã ghi sổ, đóng két chênh lệch 0 và Pivot khớp 76.000 VND. Luồng này là phần QA kỹ thuật của KAN-180. Phiếu Human UAT UAT-01 đến UAT-07 giữ trống tên tester, Actual và sign-off cho tới khi người thực hiện xác nhận. Phiếu trực tiếp trên bản sao riêng có link đến từng record trong hồ sơ evidence.

## Phiếu sign-off dành cho người thực hiện

Ghi tên tester và role thực tế, ngày giờ, DB, SHA và phiên bản Odoo. Với từng ca UAT-01 đến UAT-07, ghi Expected / Actual / PASS, FAIL hoặc BLOCKED / Screenshot / Defect ID / Retest. Tên ảnh nên có mã ca và role. Ca UAT-04 cần ghi kênh kiểm thử và giờ thực tế; chủ phiếu dùng nút Cancel khi `can_cancel_booking` cho phép. Ghi thời gian bắt đầu ca và thời gian máy chủ khi kiểm tra cutoff.

Tester ___ · Ngày giờ ___ · Số ca PASS ___ · FAIL ___ · BLOCKED ___ · Chưa chạy ___

Quyết định nghiệm thu ___ · Bằng chứng ___ · Người xác nhận ___ · Ngày xác nhận ___

## Ghi kết quả và xác nhận

Mỗi ca UAT-01 đến UAT-07 cần một bản ghi với các trường dưới đây. Kết quả browser kỹ thuật trước đó cho Manager, Cashier và vòng đời Booking là bằng chứng chuẩn bị phiên.

| UAT ID | Tester / Role | Ngày giờ ICT | Database / SHA | Expected | Actual | PASS/FAIL/BLOCKED | Screenshot | Defect ID | Retest | Acceptance / Chữ ký |
|---|---|---|---|---|---|---|---|---|---|---|
| ___ | ___ | ___ | ___ | Theo bảng ca | ___ | NOT RUN | ___ | ___ | ___ | ___ |

Phiên nghiệp vụ bổ sung chạy POS → QR đặt món → KDS → báo hết món → báo cáo. TV3 xác nhận giao dịch POS/VND, TV4 xác nhận vòng đời KDS, TV2 xác nhận số tồn liên quan, TV1 duyệt bằng chứng và người thực hiện ghi kết quả. KDS cần ghi rõ bốn mốc Chờ nấu, Đang nấu, Sẵn sàng giao và Đã giao món.

## Bàn giao ca Human UAT · 06/12/2026 ICT

KAN-179 PENDING HUMAN ACTION. Bảy ca Edge đã xác minh cho mục đích kỹ thuật. Actual nghiệp vụ, tester và chữ ký chỉ ghi khi người kiểm thử thực hiện và xác nhận. KAN-180 chờ feedback và xác nhận của nhóm. TV5-POS-01 chờ review PR #68 và hậu kiểm trên develop sau merge.

Bốn ca protected fields chạy trên Odoo 20 bằng Cashier thường, 4/4, exit 0. [Commit test](https://github.com/ThinhNguyen2005/uth-canteen-erp/commit/dc29daaa6322e0c76a6a52f426b44279c7ebcee6) · [Yêu cầu TV4 tích hợp](https://github.com/ThinhNguyen2005/uth-canteen-erp/pull/68#issuecomment-7458366653). Phiếu thực hiện UAT-01 đến UAT-07 vẫn giữ các ô Actual và xác nhận cho tester.
