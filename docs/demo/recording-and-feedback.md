# Quay demo, phản hồi và sign-off

Shot list theo thứ tự demo-plan.md. Mở đầu giới thiệu UTH Canteen và revision test. Thuyết minh mỗi bước theo thao tác, trạng thái và kết quả nhìn thấy. Kết thúc bằng các giới hạn đã xác minh. Dùng bản ghi màn hình thật sau dry run, tắt thông báo, che thông tin nhạy cảm, tránh hiển thị mật khẩu và tài khoản thật. Kiểm tra âm thanh và hình trước khi lưu file local. Chưa có video hay link.

**KAN-122 / KAN-180 · PENDING DEMO.** Database mục tiêu `uth_canteen_demo`, source tham chiếu `develop@c19254c0394316f92b723a36fb56a642c8ee52c0`. #41/#42/#43 và #62 đã vào develop. Grant có trong source, quyền tài khoản demo và workflow cần xác minh trên DB mục tiêu.

| Shot | Phần trình bày | Bằng chứng cần ghi |
|---|---|---|
| 1 | Giới thiệu dự án, revision và đăng nhập | Màn hình chào, app và role |
| 2 | Purchase/Inventory | PO, receipt, số lượng tồn trước/sau |
| 3 | POS | Đơn bán, thanh toán test và trạng thái |
| 4 | Meal Slot | List/Form/Search, mở ca, capacity |
| 5 | Booking | Tạo, Confirm, Serve và Cancel một phiếu khác, so sánh count |
| 6 | Validation và quyền | Slot Full/Closed, thử trường hợp ngoài quyền, kết quả sau reload |
| 7 | Reporting và tổng kết | Bộ lọc ngày và số liệu khớp, giới hạn còn lại |

Dry run, quay, feedback và playback thực tế: NOT RUN. Người trình bày, ngày quay, thời lượng, video gốc, link chia sẻ và lỗi phát sinh: chờ ghi. Ghi từng bước Actual / Duration / Issue / Recovery. TV5 điều phối shot Booking/Slot, TV2 phụ trách Purchase/Inventory, TV3 POS, TV1 Reporting theo phân công được xác nhận. Chỉ dùng dữ liệu demo và che thông tin đăng nhập.

Chuẩn bị tự động đã xác minh registry và quyền đọc qua RPC trên DB mục tiêu. Ba Slot và năm Booking giả lập sẵn sàng để diễn tập. Các bước POS, tồn kho, báo cáo và quay vẫn cần người phụ trách thực hiện và ghi actual.

Preflight phiên demo xác nhận cài POS/Purchase, nhưng DB hiện có 0 cấu hình POS, 0 phương thức thanh toán, 0 PO xác nhận và 0 stock move hoàn tất. **BLOCKED** với đoạn Purchase/POS/Reporting cho đến khi TV2/TV3/TV1 chuẩn bị bộ cấu hình và dữ liệu test. Booking/Slot đủ dữ liệu để chạy thử riêng. Dùng phiếu KAN-122-UAT-DEMO-SESSION cho thứ tự dry run, hướng dẫn quay và kiểm tra playback. Video, link và phản hồi thật vẫn **PENDING HUMAN ACTION**.

| Owner | Điều kiện để chạy shot | Evidence cần ghi |
|---|---|---|
| TV2 | Chọn nhà cung cấp và sản phẩm lưu kho demo, tạo PO, xác nhận và hoàn tất Receipt. | PO và Receipt, số tồn trước/sau. |
| TV3 | Tạo POS config, gắn phương thức thanh toán test và sản phẩm bán, mở phiên, thanh toán một order. | Phiên và số đơn, thanh toán, trạng thái. |
| TV1 | Xác nhận tài khoản xem báo cáo và bộ lọc ngày/múi giờ; dùng order/receipt thực tế cùng phiên demo. | Kết quả report đối chiếu với chứng từ. |
| TV4 | Xác nhận các ca biên, trạng thái, role và behavior Cancel đã thống nhất trước khi diễn. | Contract áp dụng và lỗi backend nếu có. |
| TV5 | Chạy checklist Booking/Slot với role, thu ảnh và hỗ trợ dry run. | Actual theo shot, link video sau playback và phản hồi của người xem. |

Feedback: Người xem ___ | Ngày ___ | Module ___ | Nghiệp vụ ___ | UI ___ | Security ___ | Issues ___ | Đề xuất ___ | Quyết định ___.

Final acceptance: PENDING SIGN-OFF. TV1 review tài liệu và nhóm xác nhận phân công, kết quả demo cùng phản hồi.
