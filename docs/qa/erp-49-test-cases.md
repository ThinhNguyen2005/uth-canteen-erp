# ERP-49 — Bộ ca kiểm thử dự thảo

## Đối chiếu kế hoạch với kết quả thực thi

Danh mục có 52 ID. Quantity 0/1/3/4, action lặp, duplicate, rollback, ownership, cutoff 31/30/29 phút và tranh suất qua giao dịch độc lập cần được đối chiếu theo dữ liệu từng ca. TV4 xác nhận contract cutoff và quantity 1..3 tại [PR #64](https://github.com/ThinhNguyen2005/uth-canteen-erp/pull/64#pullrequestreview-6200182025). Xem kết quả kỹ thuật tại [kế hoạch automated test](erp-56-automated-test-plan.md) và [UAT](../uat/acceptance-signoff.md). Trạng thái mỗi hàng chỉ đổi khi có log hoặc ảnh ứng với đúng dữ liệu, role và SHA của ca.

## Lịch sử khảo sát

Bộ thiết kế gồm 52 ca: [45 ca CSV](erp-49-test-cases.csv) và [7 ca Slot](erp-49-slot-retest-cases.md). Chưa thực thi ca tích hợp nào. Mỗi ca có scenario, role, preconditions, data, steps, expected/actual, evidence và priority. Expected là PENDING REVIEW vì ERP-48 và contract chưa được duyệt. Kiểm thử runtime bị BLOCKED do addon chưa cài và model booking chưa tồn tại trên develop. Đây là thiết kế, không phải kết quả test.

Concurrency: cần ít nhất hai session PostgreSQL/ORM độc lập có transaction riêng; barrier trước thao tác, chờ cả hai kết thúc, kiểm tra invariant bằng transaction thứ ba; worker thất bại tự rollback. Không dùng thao tác tuần tự hay threading.Lock giả lập database. Chi tiết retry/deadlock và expected chính xác chờ ERP-43/TV4.
