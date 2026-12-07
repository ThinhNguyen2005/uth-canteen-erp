# ERP-55 — Kiểm thử UI và quyền

## Kết quả tích hợp cập nhật

Các trạng thái BLOCKED trong phần lịch sử áp dụng cho fixture ERP-53 ngày 26/11. Checkpoint trước rebase đã xác minh trình duyệt Manager 4/4, Cashier 2/2, Booking Confirm/Serve/Cancel 3/3, cùng phạm vi đọc Booking User A/B và Internal. Bằng chứng tại hồ sơ QA TV5 ngày 06/12. Cần chạy lại kiểm tra bị ảnh hưởng trên revision tích hợp và ghi SHA từng lần. Các ca UX chưa quan sát, Direct URL theo role và đầy đủ biến thể CRUD cần log riêng.

## Lịch sử khảo sát

BLOCKED cho nghiệm thu tích hợp. Các kết quả dưới đây dựa trên probe PR #25 ngày 26/11, Odoo 20.0-20261123, DB uth_erp53_fix_20261125. Fixture dùng model 09957db và XML nhóm ERP-53 local, không có ACL slot đã duyệt.

| ID | Vai trò | Kiểm tra | Expected | Actual | Status | Owner / Evidence |
|---|---|---|---|---|---|---|
| SLOT-07/08 | Cashier thường | Gọi Open/Close qua ORM fixture | AccessError | Cả hai bị từ chối | PASS fixture | TV5 / pr25-tv5-action-probe-2026-11-26.log |
| SLOT-09 | Booking User thường | Gọi hai action qua ORM fixture | AccessError | Cả hai bị từ chối | PASS fixture | TV5 / cùng log |
| SLOT-10 | Internal không nhóm nghiệp vụ | Đọc slot fixture | AccessError | Bị từ chối, fixture không có ACL slot | PASS fixture | TV5 / cùng log |
| UI-01 | Mỗi role | Menu, list/form/search, breadcrumb, filter/group | Đúng role và action | Chưa có stack tích hợp | BLOCKED | TV5 / ERP-52–54 |
| UI-02 | Manager | Create/edit/save/discard, reload, archive, statusbar, capacity | Theo policy và dữ liệu nhất quán | Chưa chạy | BLOCKED | TV5 / ERP-51/53 |
| UI-03 | Booking User | Empty, no results, validation, nút theo state | Đúng thông báo và policy | Chưa có view booking | BLOCKED | TV5 / ERP-50 |
| SEC-01 | Các role và tổ hợp group | CRUD, scope own/other, field/action visibility | Theo ERP-48 đã duyệt | Ma trận chưa chốt | BLOCKED | TV4/TV5 |
| SEC-02 | Các role | Direct URL, RPC và server-side authorization | Không truy cập/thay đổi ngoài quyền | Chưa chạy | BLOCKED | TV4/TV5 |

Retest sau khi slot/booking, ACL và manifest sẵn sàng. Đối chiếu dữ liệu trước/sau và chạy hồi quy với tài khoản thường. Log cài ERP-53: KeyError ir.model.access. Không có ảnh giao diện tích hợp.

Cập nhật ed18146: system ORM fixture retest PASS ca không được lưu open với capacity = 0. Cài fixture với menu và view exit 0, chưa xác minh truy cập UI theo role. ERP-42/43 và phê duyệt ACL vẫn là điều kiện bắt buộc.
# Cập nhật xác minh TV5 · 03/12/2026

Registry Odoo 20 trên cây audit `e22742c` + ERP-50/52/56 xác minh Model và XML ID cho List/Form/Search của Booking và Meal Slot, hai menu và window action. Suite 12 test ngày 03/12 gồm kiểm tra ORM bằng non-superuser với grants riêng của test. Browser và RPC bằng quyền nghiệp vụ chưa chạy.

| Role / kênh | Kỳ vọng kiểm thử | Actual | Trạng thái |
|---|---|---|---|
| Manager / Browser-ORM-RPC | Slot List/Form/Search, Create/Read/Write, Open/Close, Archive theo capacity; Unlink bị từ chối. Booking actions theo ma trận. | Registry resolve. Grant và record scope nghiệp vụ còn thiếu. | BLOCKED |
| Cashier / Browser-ORM-RPC | Menu Booking và Serve trên bản ghi được cấp scope. Các thao tác ngoài quyền bị từ chối. | Grant và record scope nghiệp vụ còn thiếu. | BLOCKED |
| Booking User / Browser-ORM-RPC | Kiểm tra own/other, validation, sửa field, Duplicate và Cancel theo contract. Slot Read theo grant đã duyệt. | Grant và record scope nghiệp vụ còn thiếu. | BLOCKED |
| Non-superuser / ORM fixture | Chỉ thao tác trên scope test được cấp, từ chối ngoài scope. | Suite role fixture đạt trên audit. | PASS fixture |

Khi có grants thật, ghi lại user và nhóm, expected/actual cho từng màn hình, menu, CRUD, action, scope và direct access. Đối chiếu ERP-48 trước khi nghiệm thu.
