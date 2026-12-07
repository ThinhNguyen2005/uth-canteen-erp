# KAN-180 · Video demo và xác nhận nghiệm thu

## Video FINAL công khai

**Trạng thái KAN-180: PENDING HUMAN ACTION.** Video QA đã công bố. Nhóm còn chờ phản hồi người xem và xác nhận nghiệm thu.

| Thông tin | Giá trị |
| --- | --- |
| File | `KAN-180-UTH-CANTEEN-QA-FULL.mp4` |
| Thời lượng | **2:24**. FFmpeg đo `00:02:24.50` |
| Hình và tiếng | 1920 × 1080, H.264 và AAC stereo, thuyết minh tiếng Việt offline |
| Runtime | Odoo Community 20.0-20261123, DB VND QA cô lập `uth_kan180_pr68_2e0b82ae`, candidate `dce96cf0288e27cd30837ec4cf4832a3d40ed7eb` |
| SHA-256 của MP4 tải công khai | `f725b27d94adf5e3c07bd46d5079d03fa2089aa1a63e8a68ccbaadbf39ef2d5a` |
| Xác minh | Tải không cần đăng nhập ngày 06/12/2026 ICT, 10.189.328 bytes. SHA-256 khớp asset GitHub. FFmpeg giải mã toàn bộ hình và tiếng, exit 0. Playback Edge đã chạy đến hết trên cùng file. |

[GitHub QA prerelease](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/tag/tv5-kan122-qa-20261206) · [Tải MP4](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/download/tv5-kan122-qa-20261206/KAN-180-UTH-CANTEEN-QA-FULL.mp4) · [Tải checksum](https://github.com/ThinhNguyen2005/uth-canteen-erp/releases/download/tv5-kan122-qa-20261206/KAN-180-UTH-CANTEEN-QA-FULL.mp4.sha256) · [PR #68](https://github.com/ThinhNguyen2005/uth-canteen-erp/pull/68)

## 13 nội dung trong video

| # | Nội dung | Kết quả hiện trong video và đối chiếu trên QA |
| --- | --- | --- |
| 1 | Giới thiệu và đăng nhập | Manager đăng nhập Odoo 20. Hai ô nhập được che trong bản ghi. |
| 2 | Purchase Order | Xác nhận `P00003` trên giao diện. |
| 3 | Receipt và Inventory | `QAVN/IN/00003` Done. Tồn tăng từ 8 lên 13 sau nhập. |
| 4 | Native POS VND | Cashier mở quầy VND. Số đầu ca của phiên `00005` là 240.000 VND. |
| 5 | Tiền mặt và chuyển khoản mô phỏng | 40.000 VND tiền mặt, 36.000 VND chuyển khoản mô phỏng sau giảm giá Student 10%. Hai hóa đơn `INV/2026/00007` và `INV/2026/00008` đã ghi sổ. |
| 6 | Meal Slot | Manager xem List/Form/Search. Ca đi từ Draft sang Open rồi Closed. |
| 7 | Booking | Confirm và Serve trên một Booking, Cancel trên Booking khác. |
| 8 | Đặt món QR | Gửi giỏ hàng từ menu QR và thấy xác nhận tiếp nhận. Đơn thử dùng quầy QR riêng cùng DB QA. |
| 9 | KDS | Chờ nấu → Đang nấu → Sẵn sàng giao → Đã giao món. |
| 10 | Báo hết món | Sau khi cập nhật bên bếp, menu QR hiện Hết món và khóa ô số lượng. |
| 11 | Kiểm tra quyền | Tài khoản Internal mở Kitchen Display và nhận HTTP 403. |
| 12 | Đóng ca và đối soát | `00005` Closed. 240.000 VND đầu ca + 40.000 VND tiền mặt = 280.000 VND kiểm đếm. Két chênh lệch 0. Khoản chuyển khoản đối soát riêng. |
| 13 | Reporting | Orders Analysis lọc Invoiced, nhóm Per session, hiển thị 76.000 VND cho phiên `00005`. Ledger tồn trước và sau hai lượt bán cuối là 9 → 7. |

`TV5-POS-01` đã retest đạt trên candidate tại [PR #68](https://github.com/ThinhNguyen2005/uth-canteen-erp/pull/68). Đóng defect sau khi xác minh giao dịch mới, hai hóa đơn tổng 76.000 VND, tồn kho, két và Pivot trên `develop` sau tích hợp. Các kết quả Human UAT được ghi riêng trong [phiếu KAN-179](../uat/acceptance-signoff.md).

## Feedback và xác nhận của nhóm

Mỗi người xem ghi một dòng. Nếu có lỗi, ghi mốc video, hành vi quan sát và mã defect nếu đã lập. TV2 đối chiếu Purchase/Receipt và tồn kho, TV3 đối chiếu POS và thanh toán, TV4 đối chiếu Booking/KDS, TV1 và Leader xác nhận Reporting và phạm vi nghiệm thu. TV5 tổng hợp phản hồi.

| Người xem / vai trò | Ngày giờ ICT | Nội dung / mốc video | Nhận xét thực tế | Issue / evidence | Quyết định / xác nhận |
| --- | --- | --- | --- | --- | --- |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

| Xác nhận của nhóm | Giá trị |
| --- | --- |
| Quyết định | PENDING SIGN-OFF |
| Người xác nhận và vai trò | |
| Thời điểm ICT | |
| Link biên bản hoặc chữ ký | |

## Lịch sử kiểm chứng và phiên bản kỹ thuật

| Ngày / phiên bản | Bằng chứng giữ lại |
| --- | --- |
| 05/12/2026 · Dry-run trên `main@8ef78ab` và bản vá view/restore local | DB `uth_canteen_demo` có dữ liệu demo. Kiểm tra view Partner/POS, QR/KDS, các quyền Cashier và Kitchen, 3 ca và 5 booking. Khôi phục backup thành công sang `uth_canteen_accept`, HTTP 200. SHA-256 của **backup** `KAN-191-demo-backup.zip` là `6eb124b9ec85253d4848089f002e416e44ed930f885c8aa4910ce54562d6f67e`. |
| 06/12/2026 · Preflight restore trên `develop@cba2814` | DB `uth_pr64_qa_d1c8fdce`, Odoo 20.0-20261123 và PostgreSQL 16.14. Cấu hình `UTH Canteen Demo` dùng USD, có một phương thức thanh toán và 0 order đã thanh toán riêng trên cấu hình đó. Toàn DB seed có 5 PO xác nhận, 1 receipt hoàn tất và 12 POS order đã thanh toán. Bản restore có 12 order Done và 5 Draft toàn DB. |
| 06/12/2026 · `KAN-180-UTH-CANTEEN-E2E-TECHNICAL-PARTIAL.mp4`, `bed7e9c` | Bản quay `uth_kan180_vnd_aebddfee` có PO `P00002`, Receipt `QAVN/IN/00002`, tồn 3 → 8, Slot/Booking, QR/KDS và Internal HTTP 403. Checkout native gặp `TV5-POS-01`. Pivot 76.000 VND dùng chứng từ mẫu đã lập hóa đơn. |
| 06/12/2026 · `KAN-180-UTH-CANTEEN-FINAL-E2E-DEMO.mp4`, `dce96cf` | Bản kỹ thuật 9 shot POS phát đúng trên candidate. Phiên đầu cần áp dụng lại bảng giá Student sau khi chọn khách. Phiên kế tiếp kiểm đếm thiếu số tiền đầu ca kế thừa. Phiên `00005` đã đối soát đạt. Bản 9 shot, ảnh, ledger và clip retry được giữ trong gói evidence TV5. |

[Kịch bản ban đầu](demo-plan.md) · [Checklist bàn giao](../handover-checklist.md)
