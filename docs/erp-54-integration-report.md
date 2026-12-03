# ERP-54 — Kiểm tra tích hợp

Baseline develop 849b116. Odoo Community 20.0-20261123.

| UI / data | Backend / security | Kết quả và dependency |
|---|---|---|
| ERP-51 list/form/search | PR #25 09957db và group XML ERP-53 | Registry fixture đạt 3/3. Chờ TV4 xử lý invariant và merge model. |
| Booking list/form/search | Model, Confirm/Cancel/Serve | Chưa có backend xác minh trên develop. |
| ERP-52 actions/menu | Slot/Booking model, XML IDs view và group | Chờ ERP-50/51/53 và các quyền menu được duyệt. |
| Security load | XML nhóm → ir.access.csv → rules → views | ERP-53 fixture install/upgrade đạt. TV1 cần đổi ACL path trong manifest. Fixture chưa có ACL nghiệp vụ. |
| Capacity/count | booked_count của PR #25, booking compute dependencies | Chưa được xác minh từ booking thực tế và transaction độc lập. |

Chưa chạy E2E. Sau khi các branch được tích hợp, ghi SHA, database test, role, timezone, trạng thái và count trước/sau cho từng luồng. Ưu tiên cài/nâng cấp sạch, mở/đóng ca, create/confirm/serve/cancel, kiểm tra capacity rồi reload, lọc theo ngày và kiểm tra quyền theo ERP-48. Lưu log và ảnh tại từng bước thực thi. Không dùng log import view thay kết quả E2E.

Cập nhật: develop aefdeed, Slot ed18146, Booking/actions f65eba8, student profile 07f0845. Fixture nạp các view/menu ERP-50/51/52 và ERP-53 với manifest patch riêng. Install exit 0, runner báo 0 failed/0 errors trên 6 test tổng hợp trong log. Bốn method TestMealSlotContract chạy, gồm invariant đã sửa. Chưa cấp ACL, chưa có xác nhận UI theo role hay concurrency.

Upgrade fixture exit 0. Sáu method TV5 (4 Slot, 2 Booking), 0 failed/0 errors. Kiểm tra draft/count, confirm, serve, lặp action, quantity, duplicate, cancel và đặt lại chạy dưới system fixture. Quyền user thường và race condition chưa thực thi.
# Cập nhật bàn giao TV5 · 03/12/2026

Evidence mới nhất của đợt pre-merge dùng `develop@e22742c` cùng ERP-50/52/56 trên database test cô lập. Phần bên dưới giữ kết quả fixture lịch sử để truy vết.

| Hạng mục | Trạng thái | Evidence hoặc điều kiện |
|---|---|---|
| Backend, Odoo 20 và manifest | VERIFIED | #33, #40, #44–46 và #49 đã merge vào develop. Fresh install và upgrade cây audit ngày 02/12 đều exit 0. |
| Model, fields, actions và XML IDs | VERIFIED | Registry nạp sáu List/Form/Search views và hai window actions. ERP-50 khóa `note` khi Served/Cancelled theo invariant của ERP-44. |
| Booking workflow, rollback và capacity | VERIFIED | Suite ngày 03/12 chạy 12/12 trên cây audit với bản sửa ERP-50. Probe ngày 02/12 chạy 5/5 ca giao dịch PostgreSQL độc lập. |
| ACL, Record Rules, ownership | BLOCKED | CSV ACL nghiệp vụ trên base audit chỉ có header; rule XML là scaffold. ERP-48 vẫn là nguồn đối chiếu quyền. Kết quả role fixture chỉ áp dụng cho grant trong test. |
| Menu theo role và browser/RPC E2E | BLOCKED | Cần ERP-50 đi trước ERP-52, grant và record scope được duyệt, cùng tài khoản nghiệp vụ. Theo dõi #47 nếu flow tích hợp cần backend của PR đó. |
| Human UAT và demo | NOT RUN | Chờ tester, dry run và evidence riêng. |

Log audit ngày 02–03/12 ghi trong báo cáo bàn giao TV5. Không dùng fixture để xác nhận quyền nghiệp vụ hoặc nghiệm thu toàn bộ.
