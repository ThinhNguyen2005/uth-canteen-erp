# BÁO CÁO TỔNG KẾT ĐỒ ÁN: HỆ THỐNG QUẢN TRỊ & VẬN HÀNH CĂN TIN ĐẠI HỌC (UTH CANTEEN ERP)

**Trường:** Đại học Giao thông vận tải TP.HCM (UTH)  
**Khoa / Ngành:** Công nghệ Thông tin  
**Nhóm thực hiện:** Nhóm N2 — Dự án `uth-canteen-erp`  
**Nền tảng triển khai:** Odoo 20.0 Community Edition · PostgreSQL 16 · Docker Compose · Python 3.12  
**Phiên bản mã nguồn tham chiếu:** Nhánh `main` tại commit `8ef78ab` (tích hợp 62 PR, 0 PR tồn) kèm bản hoàn thiện UI & backup/restore ngày `05/12/2026`  
**Ngày hoàn thiện báo cáo:** 06/12/2026  

---

## TÓM TẮT ĐIỀU HÀNH & ĐỐI CHIẾU YÊU CẦU ĐỀ BÀI

Dự án **UTH Canteen ERP** số hóa toàn diện quy trình vận hành của căn tin Trường Đại học Giao thông vận tải TP.HCM (UTH), giải quyết bài toán tắc nghẽn giờ cao điểm, thất thoát nguyên vật liệu và thiếu liên thông giữa quầy thu ngân — bếp — kho. Hệ thống kết hợp **các phân hệ chuẩn của Odoo 20.0 Community** (`purchase`, `purchase_stock`, `stock`, `point_of_sale`, `pos_restaurant`, `mail`) cùng **phân hệ tùy chỉnh `canteen_management`** (`addons/canteen_management/`).

### Bảng phân công thành viên (RACI)

| Vai trò | Thành viên | Tài khoản GitHub / Jira | Epic phụ trách | Phạm vi sở hữu chính |
| :--- | :--- | :--- | :---: | :--- |
| **TV1 (Lead / DevOps)** | Thắng Nguyễn Minh | `thangvn0987` | KAN-118 | Hạ tầng Docker, kiến trúc, Git workflow, tích hợp E2E, backup/restore, tài liệu tổng thể |
| **TV2 (Purchase & Inventory)** | Trọng Nghĩa | `TN-Kieran` | KAN-119 | Chuỗi cung ứng (`purchase`, `stock`), NCC, NVL, nhập kho, backorder, kiểm kê & bàn giao dữ liệu |
| **TV3 (POS & Reporting)** | Văn Tạ Huy Thiên | `TaHuyThienVan` | KAN-120 | POS Restaurant, sơ đồ 8 bàn vật lý, bảng giá ưu đãi SV, 30+ đơn VND, đối soát doanh thu & so sánh Edu/Community |
| **TV4 (Backend & Booking)** | Dịch Viết Đức | `dichvietduc2005` | KAN-121 | Mô hình dữ liệu ORM (`canteen.meal.slot`, `canteen.meal.booking`, `res.partner`), khóa đồng thời `SELECT FOR UPDATE` |
| **TV5 (UI, Security & QA)** | Huỳnh Anh Phú | `AnhPhu2306` | KAN-122 | Giao diện XML Views/Menus, ma trận phân quyền Odoo 20 (`ir.access.csv`), automated tests, UAT & demo |
| **Repo Owner / Điều phối** | Nguyễn Hoàng Gia Thịnh | `ThinhNguyen2005` | Quản trị `KAN` | Quản trị kho mã nguồn GitHub & điều phối tiến độ Jira |

### Bảng đối chiếu Yêu cầu đề bài ↔ Kết quả dự án

| Yêu cầu đề ra (Tasks & Kết quả mong muốn) | Sản phẩm & bằng chứng trong dự án | Trạng thái | Ghi chú hoàn thiện trước khi nộp |
| :--- | :--- | :---: | :--- |
| **Task 1:** Tìm hiểu Odoo, so sánh Enterprise và Community | • Phân tích đối chiếu 7 tiêu chí tại [kan155-so-sanh-community-vs-enterprise-education.md](../functional/pos_reporting/kan155-so-sanh-community-vs-enterprise-education.md) và Chương 1 báo cáo này.<br>• Thực nghiệm đầy đủ trên Odoo Community 20.0 và đối chứng trực tiếp 3 phân hệ (`Purchase`, `Inventory`, `POS`) trên Odoo Education Online (04 ảnh đã che PII tại Mục 3.1.2). | **Hoàn tất 100%** | Đầy đủ bằng chứng Community VND & 04 ảnh thực nghiệm Education Online đã che thông tin tài khoản. |
| **Task 2:** Chọn 1 hệ thống số hóa, phân tích nghiệp vụ, lên kế hoạch, thành lập dự án & triển khai | • Hệ thống **Căn tin Đại học UTH**.<br>• Hồ sơ phân tích chuẩn IEEE 830 ([srs.md](srs.md)), Kiến trúc ([architecture.md](architecture.md)), Data Contract ([data-contract.md](data-contract.md)), AS-IS/TO-BE ([purchase_process_as_is_to_be.md](../functional/purchase_inventory/purchase_process_as_is_to_be.md)), GitFlow ([git-workflow.md](git-workflow.md)), 5 Epics Jira (`KAN-118`–`KAN-122`), 62 PR đã hợp nhất về `main`. | **Hoàn tất 100%** | Đầy đủ tài liệu phân tích, thiết kế, quy trình Git và mã nguồn tích hợp. |
| **Task 3:** Thử nghiệm nhiều module nghiệp vụ trên bản Edu và tùy chỉnh code trên bản Community | • Thử nghiệm các module chuẩn (`purchase`, `purchase_stock`, `stock`, `point_of_sale`, `pos_restaurant`, `mail`) trên Community VND và thực nghiệm trực tiếp `Purchase` / `Inventory` / `POS` trên Odoo Education Online (Mục 3.1.2).<br>• Tùy chỉnh addon `canteen_management`: 5 file model `.py`, 1 controller Web/KDS, 8 file view XML, 2 file JS, phân quyền Odoo 20 (`ir.access.csv`), 2 file demo XML, 4 file test. | **Hoàn tất 100%** | Đầy đủ ảnh đối chứng Education Online (đã che PII) và phiên POS Community VND sạch `#38`. |
| **Kết quả 1:** Sinh viên có khả năng phân tích hệ thống người dùng, trao đổi nghiệp vụ | • Đặc tả Use Case 5 phân hệ, BPMN, Data Contract v2.0, phân tích luồng QR ([KAN-157-qr-order-data-analysis.md](KAN-157-qr-order-data-analysis.md)), workflow đặt suất ([KAN-159-booking-state-workflow.md](KAN-159-booking-state-workflow.md)), biên bản đối soát liên nhóm TV2–TV3 (`tv3_pos_confirmation.md`). | **Hoàn tất 100%** | — |
| **Kết quả 2:** Tìm được module tương ứng cho các chức năng của người dùng | • Ánh xạ rõ: Mua NVL (`purchase`, `purchase_stock`) → Tồn kho (`stock`) → Quầy thu ngân & sơ đồ bàn (`point_of_sale`, `pos_restaurant`) → Theo dõi & chatter (`mail`) → Đặt cơm & QR/KDS (`canteen_management`). | **Hoàn tất 100%** | — |
| **Kết quả 3:** Tùy chỉnh tương thích theo yêu cầu khách hàng | • Addon `canteen_management` chạy trên Odoo 20.0 giải quyết đúng đặc thù căn tin UTH: chống đặt lố suất (`SELECT FOR UPDATE`), tách đơn tại bàn/mang về không tạo bàn ảo, chống giả mạo giá (Zero-Trust), idempotency theo UUIDv4, màn hình Bếp KDS & báo hết món thời gian thực, đủ view Backend `pos.order` và tab sinh viên `res.partner`. | **Hoàn tất 100%** | Đã hoàn thiện cả `pos_order_views.xml`, `res_partner_views.xml` và quyền menu `Meal Bookings` cho `group_canteen_user`. |

---

## CHƯƠNG 1: TỔNG QUAN ODOO ERP & SO SÁNH ODOO ENTERPRISE VỚI ODOO COMMUNITY

### 1.1. Tổng quan về nền tảng Odoo ERP (Phiên bản 20.0)

Odoo là nền tảng Hoạch định Nguồn lực Doanh nghiệp (ERP) mã nguồn mở viết bằng **Python** trên cơ sở dữ liệu **PostgreSQL**, sử dụng kiến trúc mô-đun hóa (Modular MVC / ORM) kết hợp hệ thống giao diện **QWeb/OWL** và phân quyền đa tầng. Tại phiên bản 20.0 (image `odoo:20.0`), Odoo tiếp tục tinh gọn cấu trúc view (`<list>`, `<chatter/>`, biểu thức `invisible` trực tiếp), hỗ trợ constraint cấp lớp ORM (`models.Constraint`, `models.UniqueIndex`) và mô hình phân quyền hợp nhất `ir.access` kết hợp `res.groups.privilege`.

Lợi thế cốt lõi khi chọn Odoo để số hóa bài toán căn tin đại học:
1. **Sẵn có chuỗi nghiệp vụ lõi:** `purchase`, `stock`, `point_of_sale`, `pos_restaurant` đáp ứng ngay tới ~75% nhu cầu chuẩn từ mua nguyên vật liệu, nhập kho, bán lẻ cảm ứng đến báo cáo doanh thu.
2. **Dễ dàng kế thừa (`_inherit`) và mở rộng:** Cho phép bổ sung các nghiệp vụ đặc thù của căn tin Việt Nam (đặt suất ăn theo ca, quét QR gọi món tại bàn không cần tài khoản, KDS riêng cho bếp) mà không sửa mã nguồn lõi của Odoo.
3. **Triển khai linh hoạt qua Container:** Dễ đóng gói bằng Docker Compose (`odoo:20.0` + `postgres:16`) để chạy đồng nhất trên máy cá nhân và máy chủ nội bộ trường học.

### 1.2. So sánh Odoo Community 20.0 và Odoo Enterprise (Education)

Bảng đối chiếu dưới đây tổng hợp từ nghiên cứu thực nghiệm trong [kan155-so-sanh-community-vs-enterprise-education.md](../functional/pos_reporting/kan155-so-sanh-community-vs-enterprise-education.md) (cột Community 20.0 đã kiểm chứng thực nghiệm bằng tiền tệ VND; cột Enterprise Education tổng hợp từ tài liệu chính thức của Odoo):

| Tiêu chí so sánh | Odoo Community 20.0 (Self-hosted Docker) | Odoo Enterprise Education (Odoo Online / SaaS) | Đánh giá phù hợp cho UTH Canteen ERP |
| :--- | :--- | :--- | :--- |
| **1. Giấy phép & chi phí** | Mã nguồn mở **LGPL-3**, miễn phí vĩnh viễn không giới hạn số người dùng; tự chủ hạ tầng & dữ liệu nội bộ trường. | Miễn phí có thời hạn phục vụ đào tạo/đồ án; vận hành thương mại thực tế phải trả phí bản quyền theo user/năm. | **Community tối ưu** cho vận hành nội bộ trường đại học dài hạn. |
| **2. Khả năng tùy chỉnh mã nguồn (Custom Code)** | **Toàn quyền** phát triển và cài đặt custom addon Python/XML/JS (`addons/canteen_management/`). | Bản SaaS Education Online **không cho phép cài custom Python module** (chỉ hỗ trợ cấu hình qua giao diện hoặc Odoo Studio). | **Community là bắt buộc** để triển khai đặt suất theo ca, khóa dòng PostgreSQL & Web QR/KDS riêng. |
| **3. Bán hàng POS & quản lý ca** | Đầy đủ mở/đóng ca, bán hàng tại bàn & mang về, hoàn tiền (`refund`), đối soát két tiền mặt, phân quyền thu ngân/quản lý. | Tương tự về lõi POS, bổ sung thêm một số giao diện Kiosk/Mobile App đóng gói sẵn. | **Community đáp ứng 100%** nhu cầu thu ngân căn tin ở mức MVP. |
| **4. Quản lý tồn kho & trừ kho từ POS** | Đầy đủ mua hàng (`purchase`), nhập kho (`stock`), nhập thiếu (`backorder`), tái đặt hàng, tự động xuất kho khi bán POS. | Bổ sung ứng dụng Barcode chuyên dụng và một số báo cáo/điều phối kho nâng cao. | **Community đáp ứng đầy đủ** chu trình NVL → POS của căn tin. |
| **5. Chính sách giá ưu đãi sinh viên** | Đáp ứng qua bảng giá (`product.pricelist`) áp dụng giảm giá theo số lượng/thời hạn, khóa quyền sửa giá ở cấp thu ngân. | Bổ sung bộ Loyalty / eWallet / Gift Card trực quan hơn. | **Community đủ đáp ứng** chính sách ưu đãi sinh viên MVP. |
| **6. Thanh toán nội địa (Việt Nam)** | Tiền mặt + Chuyển khoản xác nhận thủ công (`type = bank`). Cổng tự động VietQR/MoMo cần viết tích hợp riêng. | Tích hợp sẵn nhiều cổng thanh toán quốc tế (Stripe, Adyen...); cổng Việt Nam vẫn cần tùy chỉnh bổ sung. | **Tương đương** ở bối cảnh thanh toán nội địa Việt Nam. |
| **7. Báo cáo doanh thu & phân quyền** | Pivot/Graph/CSV chuẩn qua `report.pos.order`, khớp 100% với `pos.order` và `pos.payment`; phân quyền RBAC chi tiết qua `ir.access`. | Có thêm Odoo Studio, Spreadsheet Dashboard nâng cao và bộ Kế toán (Accounting Full). | **Community đủ dùng** cho đối soát doanh thu theo ca/món/PTTT. |

> **Ghi nhận minh bạch về đối chứng thực nghiệm:** Phần Community 20.0 đã có script xác minh [kan155-community-evidence-check.py](../functional/pos_reporting/kan155-community-evidence-check.py), bộ bằng chứng 36 đơn VND và phiên diễn tập sạch `Session #38` (`141,000 VND`, `0` Cash correction, 8 ảnh `DM-01..DM-06`). Phần Enterprise Education đã chạy thử trực tiếp `Purchase`, `Inventory`, `POS` trên Odoo Edu Online và đính kèm 04 ảnh đã che PII tại Mục 3.1.2.

### 1.3. Kết luận lựa chọn kiến trúc nền tảng

Nhóm thống nhất lựa chọn **Odoo 20.0 Community Edition (tự triển khai bằng Docker Compose + PostgreSQL 16)** làm nền tảng chính thức vì: (1) cài được mã nguồn tùy biến `canteen_management` (điều mà Odoo Education Online không hỗ trợ), (2) không phát sinh chi phí bản quyền khi bàn giao cho căn tin trường vận hành, và (3) kiểm soát hoàn toàn an ninh giao dịch đồng thời ở tầng PostgreSQL (`SELECT ... FOR UPDATE`).

---

## CHƯƠNG 2: PHÂN TÍCH NGHIỆP VỤ, LẬP KẾ HOẠCH & TỔ CHỨC DỰ ÁN

### 2.1. Hiện trạng bài toán (AS-IS) và Quy trình mục tiêu (TO-BE)

Tại căn tin Cơ sở chính UTH (phục vụ quy mô lớn sinh viên và giảng viên vào giờ cao điểm trưa 11h00–13h00), quy trình vận hành thủ công (**AS-IS**) gặp 4 điểm nghẽn chính (chi tiết tại [srs.md](srs.md) và [purchase_process_as_is_to_be.md](../functional/purchase_inventory/purchase_process_as_is_to_be.md)):
1. **Tắc nghẽn quầy thu ngân:** Sinh viên xếp hàng hai lần (xếp hàng mua phiếu/thanh toán và xếp hàng đợi nhận món).
2. **Mất đồng bộ Bếp – Quầy:** Bếp nhận đơn miệng/giấy dễ nhầm bàn, không báo hết món kịp thời lên thực đơn cho khách.
3. **Không chủ động sản lượng giờ cao điểm:** Bếp không biết trước số lượng suất cơm cần chuẩn bị theo từng khung giờ, dẫn đến thiếu món cục bộ hoặc dư thừa cuối buổi.
4. **Thất thoát nguyên vật liệu:** Đặt hàng NCC qua tin nhắn/giấy, kiểm đếm nhập kho thiếu/lỗi rời rạc, khó đối soát giữa lượng hàng nhập kho và doanh thu bán ra.

**Mô hình chuyển đổi số mục tiêu (TO-BE)** được thiết kế khép kín theo 5 phân hệ liên thông trên một cơ sở dữ liệu Odoo thống nhất:

```mermaid
flowchart LR
    A["Chuỗi cung ứng TV2 (Purchase)"] -->|"RFQ -> PO -> Nhập kho"| B["Quản trị kho TV2 (Stock)"]
    B -->|"Cung ứng NVL & Trừ tồn POS"| C["Bán lẻ POS & Báo cáo TV3"]
    D["Đặt suất trước TV4-TV5 (Meal Booking)"] -->|"Chốt số lượng suất theo ca"| E["Điều phối Bếp KDS"]
    F["Gọi món QR tại bàn / Mang về"] -->|"Kiểm tra giá Zero-Trust & Token"| C
    C -->|"Đơn đã thanh toán / QR order"| E
    E -->|"Báo hết món realtime"| F
```

### 2.2. Tác nhân hệ thống và Yêu cầu chức năng cốt lõi

Hệ thống phục vụ 5 nhóm tác nhân gắn với 4 nhóm quyền Odoo trong [canteen_security.xml](../addons/canteen_management/security/canteen_security.xml) và khách vãng lai qua QR:

1. **Quản lý Căn tin (`group_canteen_manager`):** Kế thừa quyền Bếp và Thu ngân; quản lý danh mục món hiển thị QR, in mã QR bàn/quầy, tạo và mở/đóng ca ăn, duyệt phiếu đặt nháp, hủy phiếu ngoại lệ, xem báo cáo doanh thu và tồn kho.
2. **Nhân viên Mua hàng & Kho (nhóm chuẩn `purchase`, `stock`):** Lập RFQ/PO cho 5 nhà cung cấp, xác nhận nhập kho 10 nguyên vật liệu (hỗ trợ nhập thiếu/backorder), kiểm kê điều chỉnh tồn và thiết lập quy tắc tái đặt hàng.
3. **Thu ngân / Phục vụ (`group_canteen_cashier`):** Mở/đóng phiên POS (`pos.session`), bán hàng tại bàn hoặc mang về, áp dụng bảng giá ưu đãi sinh viên, xem và xác nhận giao suất ăn đặt trước (**Serve**), bàn giao đơn đã nấu xong trên màn hình KDS.
4. **Nhân viên Bếp (`group_canteen_kitchen`):** Theo dõi ca ăn đang mở, xử lý hàng đợi chế biến trên màn hình KDS (`/canteen/kitchen`: Chờ nấu → Đang nấu → Sẵn sàng giao), bật/tắt trạng thái tạm hết món (`/canteen/kitchen/stock`).
5. **Sinh viên / Giảng viên (`group_canteen_user` & Khách QR `public`):**
   - Đặt trước suất ăn theo ca (1–3 suất/lượt, tự hủy trước giờ bắt đầu ca tối thiểu 30 phút).
   - Quét QR bàn hoặc quầy mang về để xem thực đơn thời gian thực, gửi đơn (không cần đăng nhập) và theo dõi tiến độ chế biến qua link token riêng.

### 2.3. Kế hoạch triển khai & Quản trị dự án

* **Phương pháp quản lý:** Agile/Scrum chia 3 tuần (15 ngày làm việc chính thức + giai đoạn hoàn thiện tích hợp `KAN-191`), quản lý tác vụ trên Jira (5 Epics `KAN-118`–`KAN-122`, hơn 60 task con).
* **Quy trình phát triển Git ([git-workflow.md](git-workflow.md) & [AGENTS.md](../AGENTS.md)):**
  * Nhánh `main` là bản ổn định phát hành; `develop` là nhánh tích hợp; các tính năng tách từ `develop` theo mẫu `feature/ERP-xx-...` hoặc `feature/KAN-xxx-...`.
  * Quy định ranh giới sở hữu rõ ràng giữa TV1–TV5, bắt buộc review chéo (peer review) khi chạm vùng sở hữu khác và cấm commit secrets, `.env`, `odoo.conf` hay dữ liệu thật vào Git.
  * Tổng kết tới `04/12/2026`: **62 PR** đã được xử lý và hợp nhất về `main` (`8ef78ab`), không còn PR tồn đọng.

### 2.4. Kiến trúc hệ thống & Hợp đồng dữ liệu (Data Contract)

* **Hạ tầng triển khai ([docker-compose.yml](../docker-compose.yml), [architecture.md](architecture.md)):**
  * Container `db` (`postgres:16`): lưu trữ volume `postgres_data`, healthcheck `pg_isready`.
  * Container `odoo` (`odoo:20.0`): mount read-only `./addons:/mnt/extra-addons:ro` và `./config/odoo.conf:/etc/odoo/odoo.conf:ro`, volume `odoo_data:/var/lib/odoo`, mở cổng nội bộ `127.0.0.1:8069:8069`.
* **Hợp đồng dữ liệu liên phân hệ ([data-contract.md](data-contract.md), [KAN-158](KAN-158-python-xml-contract.md), [KAN-159](KAN-159-booking-state-workflow.md)):**
  * Dùng chuẩn `product.product` để liên kết thống nhất giữa Mua hàng/Kho, POS và Ca ăn (`canteen.meal.slot`).
  * Phân biệt đơn tại bàn và mang về dựa trên `table_id` (đơn `takeaway` gắn `table_id = False`), **không tạo bàn ảo Takeaway** trong sơ đồ vật lý 3 khu vực / 8 bàn.
  * Chuẩn hóa múi giờ UTC ở tầng CSDL và chuỗi trạng thái khép kín cho cả Đặt suất (`draft → confirmed → served / cancelled`) lẫn Chế biến bếp (`received → preparing → ready → completed / cancelled`).

---

## CHƯƠNG 3: ÁNH XẠ MODULE CHUẨN & TÙY CHỈNH MÃ NGUỒN TRÊN ODOO COMMUNITY 20.0

### 3.1. Ánh xạ & Thử nghiệm các module nghiệp vụ chuẩn Odoo

#### 3.1.1. Kết quả triển khai các module chuẩn trên Odoo Community 20.0

| Chức năng người dùng | Module Odoo sử dụng | Kết quả cấu hình & thử nghiệm thực tế (Dữ liệu dự án) | Tài liệu / Bằng chứng |
| :--- | :--- | :--- | :--- |
| **Mua nguyên vật liệu từ NCC** | `purchase`, `purchase_stock` | • Chuẩn hóa **5 nhà cung cấp** và **10 nguyên vật liệu** (`is_storable=True`, `purchase_ok=True`).<br>• Kiểm thử **9 đơn mua** (`P00001`–`P00009`): 8 đơn xác nhận tổng giá trị **`12,250,000 VND`**, 1 đơn nháp (`P00009`). | [erp18_test_report.md](../functional/purchase_inventory/erp18_test_report.md), [integration_handoff](../functional/purchase_inventory/integration_handoff/README.md) |
| **Nhập kho, thiếu hàng & tồn tối thiểu** | `stock` | • Kiểm thử nhập đủ, nhập thiếu & sinh **Backorder** (`WH/IN/00010`).<br>• Kiểm thử điều chỉnh tồn kho cuối ngày, quy tắc tái đặt hàng (`Reordering Rule`) và ghi nhận chính sách tồn âm MVP (`erp22_test_report.md`). | [erp19_test_report.md](../functional/purchase_inventory/erp19_test_report.md), [erp20_test_report.md](../functional/purchase_inventory/erp20_test_report.md), [erp22_test_report.md](../functional/purchase_inventory/erp22_test_report.md) |
| **Bán lẻ tại quầy & sơ đồ bàn ăn** | `point_of_sale`, `pos_restaurant` | • Thiết lập 3 tầng/khu vực với **8 bàn vật lý** (40 chỗ ngồi), vượt kiểm định không va chạm 2D AABB.<br>• Triển khai **20 SKU** đồng bộ 5 nhóm món tiếng Việt; kiểm thử trừ tồn tự động (`UTHWH/POS/00001` trừ `-3` `UTH-DRINK-04`). | [kan150-doi-chieu-catalog-pos.md](../functional/pos_reporting/kan150-doi-chieu-catalog-pos.md), [demo-dataset-guide.md](demo-dataset-guide.md) |
| **Bảng giá ưu đãi & Báo cáo doanh thu** | `point_of_sale` (`product.pricelist`, `report.pos.order`) | • Kiểm thử giảm giá sinh viên **10%** theo số lượng & hiệu lực qua `product.pricelist`, chặn thu ngân tự sửa giá (`AccessError`).<br>• Đối soát **4 phiên đóng (`Sessions #25–#28`), 36 đơn hoàn tất = `1,387,000 VND`** (`916,000 VND` tiền mặt / 25 đơn; `471,000 VND` chuyển khoản mô phỏng / 11 đơn), **sai lệch = `0`**.<br>• Diễn tập phiên POS VND sạch **`Session #38` (`UTH Canteen - Main Counter/00035`)**: mở ca `556,000 VND` -> 4 đơn (`141,000 VND`: `56,000` tiền mặt + `85,000` CK mô phỏng, giảm giá SV 10% `35,000 -> 31,500 VND`) -> phiếu xuất `UTHWH/POS/00004` trừ `UTH-DRINK-04` (`45 -> 43`) -> đóng ca `612,000 VND`, **chênh lệch `0`, `0` dòng `Cash correction`** (kèm 8 ảnh `DM-01..DM-06`). | [kan152-uu-dai-sinh-vien-vnd.md](../functional/pos_reporting/kan152-uu-dai-sinh-vien-vnd.md), [kan153-bao-cao-doanh-thu-pos-vnd.md](../functional/pos_reporting/kan153-bao-cao-doanh-thu-pos-vnd.md), [kan156-kich-ban-demo-pos-vnd.md](../functional/pos_reporting/kan156-kich-ban-demo-pos-vnd.md) |
| **Nhật ký trao đổi & theo dõi chứng từ** | `mail` | • Kế thừa `mail.thread` trên `canteen.meal.slot` và `canteen.meal.booking` cùng `<chatter/>` trên form Odoo 20 để lưu vết thay đổi trạng thái và ghi chú. | [canteen_meal_booking.py](../addons/canteen_management/models/canteen_meal_booking.py) |

> **Ghi chú đối soát dữ liệu TV2 (`REC-14`):** Gói bàn giao `integration_handoff` của TV2 phát hiện sai lệch giá vốn chuẩn (`standard_cost_vnd`) trên 3 mã nguồn DB cũ (`Gạo ST25`, `Bánh phở tươi`, `Sữa đặc Ông Thọ`), đã được gắn cờ `REVIEW_REQUIRED` trong `reconciliation.csv` và chuẩn hóa lại trong [canteen_purchase_demo.xml](../addons/canteen_management/demo/canteen_purchase_demo.xml).

#### 3.1.2. Thử nghiệm các module nghiệp vụ trên bản Odoo Education Online

Để đáp ứng trọn vẹn yêu cầu *"Thử nghiệm nhiều module nghiệp vụ trên bản Edu"* và làm cơ sở đối chứng thực nghiệm cho [KAN-155](../functional/pos_reporting/kan155-so-sanh-community-vs-enterprise-education.md), nhóm đã khởi tạo database trực tuyến trên **Odoo Education Online**, chạy thử các phân hệ chuẩn (`Purchase`, `Inventory`, `Point of Sale`) và lưu trữ 04 ảnh minh chứng (đã crop/che thông tin tài khoản) trong kho mã nguồn:

| Phân hệ thử nghiệm trên Odoo Edu Online | Thao tác thực nghiệm & kết quả ghi nhận | Ảnh minh chứng (đã che PII) |
| :--- | :--- | :--- |
| **1. Purchase (Mua hàng — RFQ & PO)** | Khởi tạo màn hình Yêu cầu báo giá (RFQ), tạo nhà cung cấp thử nghiệm `Test Supplier KAN155` và xác nhận đơn mua `P00001` cho `1,00 Flour`. | [kan155-edu-01-purchase-rfq.png](../functional/pos_reporting/screenshots/education/kan155-edu-01-purchase-rfq.png) |
| **2. Inventory (Phiếu nhập & Tổng quan kho)** | Xác nhận phiếu nhập kho `WH/IN/00001` liên kết `P00001` từ trạng thái `Sẵn sàng` sang `Hoàn tất` (số lượng nhận `1,00`), đối chiếu màn hình Tổng quan Tồn kho (`Phiếu nhập kho`, `Lệnh giao hàng`, `PoS Orders`). | [kan155-edu-02-purchase-receipt-done.png](../functional/pos_reporting/screenshots/education/kan155-edu-02-purchase-receipt-done.png)<br>[kan155-edu-03-inventory-overview.png](../functional/pos_reporting/screenshots/education/kan155-edu-03-inventory-overview.png) |
| **3. Point of Sale (Bán hàng tại quầy)** | Mở ca đầu ca `0 đ`, chọn sản phẩm mẫu `1 x Wholemeal loaf` (`3 đ`), thanh toán tiền mặt, đối soát cuối ca `3 đ` (chênh lệch `0 đ`) và đóng ca thành công. | [kan155-edu-04-pos-bakery-order.png](../functional/pos_reporting/screenshots/education/kan155-edu-04-pos-bakery-order.png) |

**Kết luận đối chứng thực nghiệm Edu vs. Community:**
- Các phân hệ chuẩn (`Purchase`, `Inventory`, `Point of Sale`) hoạt động ổn định và tương đồng về luồng lõi trên cả hai phiên bản.
- Tuy nhiên, môi trường **Odoo Education Online (SaaS)** **không cho phép tải lên hoặc cài đặt custom Python addon** (`addons/canteen_management/` phục vụ đặt suất ăn theo ca, KDS bếp và QR tự gọi món) và chỉ cấp phép học thuật có thời hạn. Do đó, lựa chọn **Odoo Community 20.0 tự triển khai** là phương án bắt buộc và tối ưu cho UTH Canteen ERP.

---

### 3.2. Tùy chỉnh mã nguồn Addon `canteen_management` trên Odoo Community 20.0

Toàn bộ phần tùy biến được đóng gói thành module độc lập `canteen_management` (phiên bản `20.0.1.0.0`, giấy phép `LGPL-3`, khai báo tại [__manifest__.py](../addons/canteen_management/__manifest__.py)):

```text
addons/canteen_management/
├── __manifest__.py                  # Khai báo 6 dependencies chuẩn + python qrcode + 11 data XML/CSV + 2 demo XML
├── controllers/canteen.py           # 8 HTTP/JSON endpoints cho Khách QR, KDS Bếp và Báo hết món
├── data/ir_sequence_data.xml        # Sequence tự sinh mã đặt suất BKG-YYYYMMDD-XXXX
├── demo/
│   ├── canteen_demo_data.xml        # 3 khách hàng, 2 nhân viên, 13 món, 3 tầng, 8 bàn, POS config, 3 ca ăn, 5 phiếu mẫu
│   └── canteen_purchase_demo.xml    # 5 NCC + 10 NVL mẫu chuẩn hóa Odoo 20 (is_storable=True)
├── models/
│   ├── canteen_meal_slot.py         # Quản lý ca ăn, sức chứa, khóa dòng PostgreSQL & đồng bộ trạng thái đầy chỗ
│   ├── canteen_meal_booking.py      # Đặt suất theo ca, kiểm tra 1–3 suất, hạn hủy 30 phút, guard chống ghi lậu state
│   ├── res_partner.py               # Mở rộng hồ sơ sinh viên UTH (is_canteen_student, MSSV duy nhất, lớp/khoa)
│   ├── canteen_catalog.py           # Mở rộng product.template, pos.config (QR quầy), restaurant.table (QR bàn)
│   └── canteen_pos_order.py         # Mở rộng pos.order: tính giá Zero-Trust, idempotency UUIDv4, đồng bộ KDS
├── security/
│   ├── canteen_security.xml         # Category, res.groups.privilege và 4 nhóm quyền Căn tin
│   └── ir.access.csv                # 7 rule ACL/Domain chuẩn Odoo 20 cho 4 vai trò
├── static/src/js/
│   ├── canteen.js                   # Giỏ hàng QR phía client + giao diện KDS polling 5s & chuông Web Audio
│   └── tracking.js                  # Tự làm mới trang theo dõi trạng thái đơn của khách mỗi 8 giây
├── tests/                           # Bộ test tự động Odoo (TransactionCase + concurrency probe)
└── views/                           # 8 tệp XML giao diện Backend & QWeb Public/KDS
```

#### 3.2.1. Phân hệ Đặt trước suất ăn theo ca (`canteen.meal.slot`, `canteen.meal.booking`, `res.partner`)

* **Quản lý ca ăn (`canteen.meal.slot`):**
  * Vòng đời 4 trạng thái: `draft` → `open` ↔ `full` → `closed`.
  * Ràng buộc mức DB (`models.Constraint`): `start_at < end_at`, `capacity >= 0`, `booked_count >= 0`, `booked_count <= capacity`, ca `open` phải có `capacity > 0`.
  * Tự động cập nhật `booked_count` (stored compute) từ các phiếu `confirmed` và `served`, đồng bộ tự động giữa `open` và `full`.
* **Quản lý đặt suất & An toàn đồng thời (`canteen.meal.booking`):**
  * Vòng đời 4 trạng thái: `draft` (nháp nội bộ) → `confirmed` → `served` (hoặc `cancelled`).
  * **Chống overbooking đồng thời:** Phương thức `create_booking_safe()` và `create()` sử dụng khóa dòng PostgreSQL `SELECT ... FROM canteen_meal_slot WHERE id IN ... ORDER BY id ASC FOR UPDATE` (có `lock_timeout = 3000ms` và giữ nguyên lỗi serialization/deadlock `40001`/`40P01` để Odoo tự retry).
  * **Chống đặt trùng & giới hạn suất:** Partial unique index `(partner_id, slot_id) WHERE state = 'confirmed'`; mỗi lượt chỉ đặt `1`–`3` suất (`CHECK(quantity >= 1 AND quantity <= 3)`).
  * **Bảo mật luồng nghiệp vụ:** Sinh viên/người đặt chỉ tự hủy phiếu `confirmed` của chính mình trước giờ bắt đầu ca tối thiểu **30 phút** (`CANCEL_DEADLINE_MINUTES = 30`); chặn ghi trực tiếp `state`, khóa sửa `partner_id`, `slot_id`, `quantity` sau khi đã xác nhận; chặn xóa phiếu đã `confirmed`/`served`.
* **Mở rộng đối tác sinh viên (`res.partner`):** Bổ sung `is_canteen_student`, `canteen_student_code` (ràng buộc `UniqueIndex` không trùng MSSV và không chứa khoảng trắng) và `canteen_student_class`.

#### 3.2.2. Phân hệ Gọi món bằng mã QR động & Điều phối Bếp KDS

* **Quản lý QR & Thực đơn (`canteen_catalog.py` + `product_template_views.xml` + `pos_config_views.xml` + `restaurant_table_views.xml`):**
  * Trên `product.template`: thêm tab **Canteen menu** với 3 trường `canteen_published`, `canteen_is_out_of_stock`, `canteen_category` (`rice`, `noodle`, `drink`, `snack`, `fastfood`).
  * Trên `pos.config` và `restaurant.table`: sinh token ngẫu nhiên 32 ký tự (`token_urlsafe(24)`), ràng buộc `UNIQUE`, và nút **Takeaway QR** / **Table QR** cho Quản lý tải ảnh QR PNG từ endpoint `/canteen/qr-code/<token>` (dùng thư viện `qrcode`).
* **Xử lý đơn QR Zero-Trust & Idempotency (`canteen_pos_order.py`):**
  * Khách quét QR truy cập `/canteen/qr/<token>` (không cần đăng nhập): server kiểm tra phiên POS đang `opened`, tách biệt tự động `dine_in` (nếu là token bàn) và `takeaway` (`table_id = False` nếu là token quầy).
  * Gửi đơn qua `POST /canteen/api/order/create`: server kiểm tra UUIDv4 `canteen_request_key` + băm SHA-256 giỏ hàng (`canteen_request_hash`) để chống gửi đúp khi mạng chập chờn; **tự tính lại đơn giá từ bảng giá POS (`_canteen_unit_price`) và từ chối nếu lệch giá hoặc món đang hết (`canteen_is_out_of_stock`)**.
  * Sinh `canteen_tracking_token` (32 ký tự ngẫu nhiên, chống đoán ID tuần tự IDOR) và chuyển khách sang `/canteen/order/<token>` tự cập nhật trạng thái mỗi **8 giây** ([tracking.js](../addons/canteen_management/static/src/js/tracking.js)).
  * Đồng thời đồng bộ đơn mới sang màn hình POS qua `config.notify_synchronisation(...)` và hỗ trợ chuyển đơn POS thường đã thanh toán (`_send_order`) sang KDS.
* **Màn hình Bếp KDS & Báo hết món (`controllers/canteen.py` + `canteen_public.xml` + `canteen.js`):**
  * Endpoint `/canteen/kitchen`: truy cập bởi **Kitchen Staff** và **Cashier Staff** (cùng **Manager** do kế thừa nhóm), hiển thị 3 cột trạng thái (`Chờ nấu` / `Đang nấu` / `Sẵn sàng giao`), tự polling `/canteen/kitchen/queue` mỗi **5 giây** và phát âm thanh chuông Web Audio khi có đơn `received` mới.
  * Phân quyền thao tác chuyển trạng thái (`/canteen/kitchen/advance` kèm khóa dòng): Bếp chuyển `received → preparing → ready`; Thu ngân xác nhận `ready → completed`.
  * Endpoint `/canteen/kitchen/stock`: Bếp bật/tắt tức thời nút **Báo hết món / Mở bán lại**, cập nhật ngay lên trang QR của khách hàng.

#### 3.2.3. Ma trận phân quyền RBAC trên Odoo 20 (`canteen_security.xml` & `ir.access.csv`)

Module khai báo 4 nhóm quyền phân cấp trong [canteen_security.xml](../addons/canteen_management/security/canteen_security.xml) (`group_canteen_user` → `group_canteen_kitchen` & `group_canteen_cashier` → `group_canteen_manager`) và 7 quy tắc truy cập kèm domain trong [ir.access.csv](../addons/canteen_management/security/ir.access.csv):

| Nhóm quyền | `canteen.meal.slot` | `canteen.meal.booking` | KDS (`/canteen/kitchen`) | Hồ sơ SV (`res.partner`) & In QR |
| :--- | :--- | :--- | :--- | :--- |
| `group_canteen_user` (Khách / SV) | Đọc (`r`) ca `active` & `open/full/closed` (chỉ đặt được ca `open`) | Tạo/Đọc/Sửa (`cru`) + nút tự hủy **chỉ phiếu của mình** (trước hạn 30 phút) | Không có quyền (403) | Không xem/sửa trường SV; không in QR |
| `group_canteen_kitchen` (Bếp) | Đọc (`r`) ca `active` & `open/full` | Theo quyền kế thừa `user` | Xem queue, nhận & báo nấu xong, báo hết món | Không xem/sửa trường SV; không in QR |
| `group_canteen_cashier` (Thu ngân) | Đọc (`r`) ca `active` & `open/full` | Đọc (`r`) phiếu `confirmed/served` thuộc ca `active` & `open/full` + `Serve` | Xem queue, xác nhận **Đã giao món** | Đọc (`readonly`) thông tin SV; không sửa/tạo trường SV |
| `group_canteen_manager` (Quản lý) | Tạo/Đọc/Sửa (`cru`) tất cả ca | Tạo/Đọc/Sửa (`cru`) tất cả phiếu | Kế thừa toàn bộ quyền Bếp & Thu ngân | Toàn quyền đọc/ghi hồ sơ SV, in QR & cấu hình món |

---

### 3.4. Giao diện, phân quyền và kiểm thử (TV5)

- Booking và Meal Slot có List/Form/Search, menu và window action trên Odoo Community 20. Booking Form dùng `can_cancel_booking` cho nút Cancel và khóa Note ở trạng thái Served/Cancelled. Confirm dành cho Manager, Serve dành cho Cashier/Manager theo trạng thái hợp lệ.
- Bốn nhóm Canteen User, Kitchen, Cashier và Manager được kiểm tra cùng quyền kế thừa. Grant Odoo 20 áp dụng domain theo vai trò và `partner_id` cho phạm vi chính chủ. Quyền hiển thị nút và kiểm tra quyền ở backend đều được đối chiếu.
- Bằng chứng kỹ thuật bao gồm kiểm thử addon, bộ tích hợp, trình duyệt theo vai trò và vòng đời Booking. [Biên bản UAT](uat/acceptance-signoff.md) và [hồ sơ Demo](demo/recording-and-feedback.md) ghi riêng kết quả chuẩn bị, ca nghiệp vụ, defect, retest và xác nhận của người thực hiện.

## CHƯƠNG 4: KIỂM THỬ, ĐÁNH GIÁ MỨC ĐỘ HOÀN THIỆN & HƯỚNG PHÁT TRIỂN

### 4.1. Tổng hợp kết quả kiểm thử toàn diện (Cập nhật 05/12/2026)

| Tầng kiểm thử | Công cụ / Tệp nguồn | Kết quả ghi nhận | Phạm vi & Ghi chú trung thực |
| :--- | :--- | :---: | :--- |
| **1. Kiểm thử tích hợp & hợp đồng dữ liệu** | [test_integration_suite.py](../scripts/test_integration_suite.py) | **29 / 29 PASS** (exit `0`) | Kiểm tra manifest, ACL, CSV TV2, 13 món & 8 bàn AABB trong XML, giả lập IDOR, Price Tampering, concurrency lock. |
| **2. Kiểm thử tự động trong Odoo 20** | [tests/](../addons/canteen_management/tests/test_booking_contract.py) | **16 / 16 PASS** (`0 failed`, exit `0`) | Chạy `--test-tags /canteen_management` trên `uth_canteen_demo`: `7` `TestBookingContract` + `4` `TestMealSlotContract` + `5` `TestBookingRoleScope` (`18` post-tests khi tính thêm 2 suite JS gốc `web`). |
| **3. Kiểm toán phát hành & bàn giao** | [verify_release_mvp.py](../scripts/verify_release_mvp.py), [verify_handover_suite.py](../scripts/verify_handover_suite.py), [test_db_archive.py](../scripts/test_db_archive.py) | **18 / 18**, **15 / 15**, **2 / 2 PASS** | Chạy với `CANTEEN_RELEASE_ARCHIVE=.\backups\KAN-191-demo-backup.zip` (`SHA-256: 6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`). |
| **4. Kiểm thử khôi phục sạch (Clean Restore)** | [restore_db.ps1](../scripts/restore_db.ps1), [db_archive.py](../scripts/db_archive.py) | **PASS** (`exit 0`, `HTTP 200`) | Phục hồi thật từ `KAN-191-demo-backup.zip` sang DB mới `uth_canteen_accept` (`3` ca ăn, `5` phiếu mẫu, giao diện login Odoo hoạt động bình thường). |
| **5. Kiểm thử E2E trên trình duyệt (3 vai trò)** | Odoo Web `http://localhost:8069` (`uth_canteen_demo`) | **PASS 100%** | Kiểm chứng thực tế `admin` (tab sinh viên `res.partner`, cột `pos.order`, mở phiên POS, QR PNG, gửi đơn QR, KDS 3 cột, báo hết món), `cashier@uth.edu.vn` (thấy đơn booking & KDS) và `kitchen@uth.edu.vn` (Meal Slots, KDS, báo hết món). |
| **6. Đối soát nghiệp vụ TV2 & TV3** | `functional/purchase_inventory/`, `functional/pos_reporting/` | **PASS 100%** (có ảnh & script tái kiểm) | TV2: 8 PO = `12,250,000 VND`, backorder, reordering. TV3: 4 phiên / 36 đơn = `1,387,000 VND` + phiên diễn tập sạch `Session #38` (4 đơn = `141,000 VND`, `556,000 -> 612,000 VND`, `0` Cash correction, phiếu `UTHWH/POS/00004` trừ `-2` `UTH-DRINK-04`), đủ 8 ảnh Community & 4 ảnh Education đã che PII. |

Bốn ảnh đối chứng Odoo Education Online của PR #67 nằm ở Mục 3.1.2. Phiên POS VND sạch `#38` và bộ ảnh DM-01 đến DM-06 thuộc hồ sơ TV3. Video QA FINAL của TV5 ghi riêng phiên `00005` trên candidate PR #68.

### 4.2. Đánh giá mức độ hoàn thiện (Chức năng & Giao diện)

#### Những điểm đã hoàn thiện tốt
* **Đầy đủ toàn bộ luồng nghiệp vụ cốt lõi từ đầu đến cuối:** Purchase → Stock → POS Restaurant → QR Table/Takeaway Ordering → Kitchen KDS → Meal Slot Booking.
* **Chất lượng kỹ thuật vượt chuẩn đồ án thông thường:** Áp dụng khóa dòng PostgreSQL chống overbooking, kiểm tra giá Zero-Trust phía server, idempotency UUIDv4 + SHA-256 chống đúp đơn, phân quyền theo domain Odoo 20 (`ir.access.csv`), tách dữ liệu demo hoàn chỉnh tương thích Odoo 20.
* **Giao diện vận hành thực tế đầy đủ cho mọi vai trò:**
  * Backend Odoo: List/Form/Search cho Meal Slots & Meal Bookings, Menu Operations/Configuration, tab `Canteen menu` trên Product, nút QR trên POS Config & Restaurant Table.
  * Web Portal & KDS (`canteen_public.xml`): Responsive cho điện thoại sinh viên đặt QR, trang theo dõi trạng thái đơn, màn hình Bếp KDS 3 cột có âm thanh cảnh báo và trang báo hết món.

#### Các điểm còn lại cần hoàn tất ở phía nhân sự trước khi nộp
1. **Nghiệm thu UAT thực tế và Video Demo (`KAN-179`, `KAN-180`).** Đã hoàn tất dry-run trên `uth_canteen_demo`, ghi nhận phiên POS VND sạch `#38` và bốn ảnh Odoo Education Online ở Mục 3.1.2. Video QA FINAL 2:24 đã công bố từ bản sao VND. Người kiểm thử thực hiện và ký [phiếu Human UAT](uat/acceptance-signoff.md). Người xem và nhóm xác nhận [video đã công bố](demo/recording-and-feedback.md).
2. **Tính năng ngoài phạm vi MVP (Phase 2):** Thanh toán trực tuyến tự động VietQR/MoMo/VNPay qua webhook, cron tự động hủy phiếu No-show sau 15 phút (hiện mới có thiết kế ở SRS), và ứng dụng mobile native / thẻ sinh viên RFID.

TV5 đánh giá phần triển khai kỹ thuật theo từng revision. KAN-179 còn chờ Actual, ảnh và sign-off của tester cho bảy ca. KAN-180 có video công khai và playback đã kiểm chứng, còn chờ feedback và xác nhận nhóm. TV5 đã restore độc lập gói chính thức trên PostgreSQL 16.14, Odoo login HTTP 200. Release MVP đạt 18/18 và Handover 15/15 ở detached HEAD. Handover trên nhánh PR đạt 14/15 do TC-HO-15. Probe concurrency mới đạt 5/5. Việc đồng bộ chứng từ Jira còn phụ thuộc phiên truy cập dự án.

Trong lượt 06/12, TV5 chạy bảy ca trình duyệt trên bản sao QA, bao gồm cutoff, phạm vi chính chủ, vòng đời Booking và validation. Bản quay VND ghi nhận luồng mua hàng, nhập kho, đặt món QR và các trạng thái bếp. Pivot doanh thu khớp 76.000 VND khi chỉ lọc giao dịch đã lập hóa đơn. Trên candidate PR #68, TV5 đã ghi nhận hai khoản thanh toán mới, tổng 76.000 VND, hai hóa đơn ghi sổ, tồn sau hai đơn giảm 9 → 7, két chênh lệch 0 và Pivot khớp đúng phiên. Phần kiểm thử candidate chờ review và kiểm tra lại trên develop. Nghiệm thu người dùng và phản hồi demo sẽ được bổ sung khi thực hiện xong.

### 4.3. Hướng phát triển giai đoạn tiếp theo (Phase 2)

1. Tích hợp cổng thanh toán **VietQR / MoMo** kèm webhook xác nhận thanh toán tự động ngay trên trang `/canteen/qr/<token>`.
2. Bổ sung **Scheduled Action (`ir.cron`)** tự động chuyển các phiếu `confirmed` quá hạn 15 phút sang trạng thái `cancelled` (`No-show`) và giải phóng sức chứa ca ăn.
3. Xây dựng báo cáo tổng hợp đối soát nguyên vật liệu tiêu hao theo công thức định mức (BoM) món ăn và mở rộng ứng dụng di động cho sinh viên.

---

## PHỤ LỤC: DANH MỤC TÀI LIỆU THAM CHIẾU TRONG KHO MÃ NGUỒN

* **Tổng quan & Cài đặt:** [README.md](../README.md) · [docs/setup.md](setup.md) · [docs/release-mvp-guide.md](release-mvp-guide.md)
* **Phân tích & Kiến trúc:** [docs/srs.md](srs.md) · [docs/architecture.md](architecture.md) · [docs/data-contract.md](data-contract.md) · [docs/KAN-157-qr-order-data-analysis.md](KAN-157-qr-order-data-analysis.md) · [docs/KAN-158-python-xml-contract.md](KAN-158-python-xml-contract.md) · [docs/KAN-159-booking-state-workflow.md](KAN-159-booking-state-workflow.md)
* **Nghiệp vụ & Đối chứng Edu/Community:** [functional/purchase_inventory/](../functional/purchase_inventory/purchase_process_as_is_to_be.md) · [functional/pos_reporting/kan155-so-sanh-community-vs-enterprise-education.md](../functional/pos_reporting/kan155-so-sanh-community-vs-enterprise-education.md) · [functional/pos_reporting/kan153-bao-cao-doanh-thu-pos-vnd.md](../functional/pos_reporting/kan153-bao-cao-doanh-thu-pos-vnd.md)
* **Kiểm thử & Bàn giao:** [docs/integration-test-report.md](integration-test-report.md) · [docs/qa/erp-49-test-cases.md](qa/erp-49-test-cases.md) · [docs/security/erp-48-permission-matrix.md](security/erp-48-permission-matrix.md) · [docs/handover-checklist.md](handover-checklist.md) · [docs/presentation-slide-deck.md](presentation-slide-deck.md)

### Cập nhật nghiệm thu kỹ thuật TV5 · 06/12/2026 ICT

Video QA ghi thao tác Odoo 20 thực tế ở PR #68 `dce96cf0288e27cd30837ec4cf4832a3d40ed7eb`, database `uth_kan180_pr68_2e0b82ae`. Đăng nhập Manager với ô nhập được che, Purchase, Receipt/Inventory, POS VND, tiền mặt và chuyển khoản mô phỏng, Meal Slots, Booking Confirm/Serve/Cancel, QR, bốn trạng thái KDS, báo hết món, Internal bị từ chối, đóng phiên/đối soát và Reporting. Hai khoản thu 40.000 và 36.000 VND thuộc phiên POS `00005`, Pivot 76.000 VND, két chênh lệch 0. Đơn QR dùng một quầy riêng trong cùng DB QA. Video có thuyết minh tiếng Việt offline, FFmpeg giải mã đến hết, Edge phát đến hết và file tải từ GitHub khớp SHA-256 `f725b27d94adf5e3c07bd46d5079d03fa2089aa1a63e8a68ccbaadbf39ef2d5a`. [GitHub QA prerelease](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/tag/tv5-kan122-qa-20261206) · [Tải MP4](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/download/tv5-kan122-qa-20261206/KAN-180-UTH-CANTEEN-QA-FULL.mp4).

Bốn ca protected fields chạy trên Odoo 20 bằng Cashier thường, 4/4, exit 0. [Commit test](https://github.com/ThinhNguyen2005/uth-canteen-erp/commit/dc29daaa6322e0c76a6a52f426b44279c7ebcee6) · [Yêu cầu TV4 tích hợp](https://github.com/ThinhNguyen2005/uth-canteen-erp/pull/68#issuecomment-7458366653).

KAN-179 PENDING HUMAN ACTION. Bảy ca Edge đã xác minh cho mục đích kỹ thuật. Actual nghiệp vụ, tester và chữ ký chỉ ghi khi người kiểm thử thực hiện và xác nhận. KAN-180 chờ feedback và xác nhận của nhóm. TV5-POS-01 chờ review PR #68 và hậu kiểm trên develop sau merge.

KAN-169 đến KAN-178 giữ Done theo checkpoint của nhóm. KAN-179 và KAN-180 còn chờ các xác nhận nêu trên. KAN-122 giữ In Progress. Hồ sơ local đã ghi nhận bằng chứng kỹ thuật và link video. Jira còn chờ phiên có quyền cập nhật.
