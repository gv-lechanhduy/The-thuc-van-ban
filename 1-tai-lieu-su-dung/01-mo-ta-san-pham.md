# Chuẩn hóa văn bản NĐ 30 và slide (VBND30) v1.0.0

**Đưa file Word, PDF, PowerPoint thô về đúng thể thức trong vài phút, ngay trên máy của bạn, không gửi dữ liệu ra ngoài.**

| Mục | Nội dung |
| --- | --- |
| Phiên bản | v1.0.0, phát hành 02/12/2026 |
| Khách hàng / chủ sở hữu | Sản phẩm riêng của Thevancorp-1801808400 |
| Tác giả | Thevancorp-1801808400 |
| Địa chỉ truy cập | Cài trên máy (mở trong trình duyệt tại địa chỉ 127.0.0.1) hoặc bản web tĩnh trên GitHub Pages |

## 1. Giải quyết vấn đề gì

Văn bản Word, PDF và slide thô thường sai thể thức Nghị định 30/2020/NĐ-CP (quốc hiệu, tiêu ngữ, số ký hiệu, lề, cỡ chữ, nơi nhận) hoặc slide dài chữ, thiếu mục lục và số trang. Chỉnh tay từng văn bản mất nhiều phút và khó đồng nhất giữa nhiều người soạn. Văn bản hành chính lại chứa thông tin nội bộ nên không nên đưa lên dịch vụ trực tuyến.

| Mục tiêu | Trước đây | Mục tiêu | Đo lại vào |
| --- | --- | --- | --- |
| Thời gian từ file thô đến văn bản đúng thể thức | Chưa đo (chỉnh tay) | Dưới 2 phút mỗi văn bản | Chưa đặt |
| Dữ liệu người dùng gửi ra ngoài máy | 0 byte | 0 byte (trừ lần đầu tải bộ chạy Python ở bản web) | Liên tục |

## 2. Ai dùng, để xong việc gì

| Vai trò | Khi | Sản phẩm giúp xong việc | Kết quả |
| --- | --- | --- | --- |
| Văn thư cơ quan | Nhận bản thảo Word trước giờ ban hành | Đưa bản thảo về đúng thể thức văn bản hành chính | File Word đúng thể thức, ký ban hành ngay |
| Nhân viên doanh nghiệp, nhà trường | Cần văn bản nội bộ hoặc gửi ra ngoài trông chuẩn mực | Soạn nhanh theo mẫu của tổ chức | Văn bản đồng nhất giữa nhiều người soạn |
| Văn thư | Có file PDF cần ban hành hoặc lưu trữ | Gắn dấu trang, watermark, chữ ký, mộc, số trang | PDF dùng được ngay |
| Giảng viên, người thuyết trình | Có PowerPoint thô sát giờ trình bày | Biến thành slide gọn, đúng chuẩn | Slide không tràn chữ, có mục lục và số trang |
| Văn thư, trợ lý | Có hàng chục file cùng loại | Xử lý cả lô | Một file ZIP kèm báo cáo |
| Người dùng máy không cài được phần mềm | Dùng máy công cộng hoặc máy bị khóa quyền | Dùng công cụ mà không cài gì | Mở trang web là dùng được |

## 3. Tính năng

| Nhóm | Tính năng | Ai dùng |
| --- | --- | --- |
| Văn bản | Đọc file Word, TXT, PDF có chữ và tự điền form (CC-001) | Mọi người dùng |
| Văn bản | Dựng file Word đúng thể thức đã chọn (CC-002) | Mọi người dùng |
| Văn bản | Rà soát thông tin theo thể thức (CC-003) | Mọi người dùng |
| Văn bản | Dò và dọn ký tự lạ do sao chép (CC-004) | Mọi người dùng |
| PDF | Dấu trang, watermark chữ hoặc hình, chữ ký, mộc, số trang, lưu dạng ảnh (CC-005) | Mọi người dùng |
| Slide | Kiểm tra theo chuẩn và chuẩn hóa slide (CC-006, CC-007) | Mọi người dùng |
| Hàng loạt | Xử lý nhiều file hoặc cả thư mục, tải ZIP kèm BAO-CAO.csv (CC-008) | Mọi người dùng |
| Thể thức | 8 thể thức văn bản và 7 kiểu slide, bật tắt từng thành phần, tùy chỉnh trình bày (CC-009) | Mọi người dùng |
| Cách chạy | Chạy trên máy không cần mạng, hoặc trên trình duyệt không cần cài (CC-010) | Mọi người dùng |

**Chưa có ở phiên bản này:** đọc file .doc và .ppt cũ (hãy lưu lại thành .docx, .pptx), PDF dạng ảnh quét (không có lớp chữ), tài khoản và lưu lịch sử văn bản.

## 4. Quy tắc nghiệp vụ chính

- Ngày nhỏ hơn 10 và tháng 1, 2 được ghi thêm số 0: 05/01/2024 thành "ngày 05 tháng 01 năm 2024"; 05/03/2024 thành "ngày 05 tháng 3 năm 2024".
- Số nhỏ hơn 10 ghi hai chữ số, ký hiệu viết hoa: số 5, "snv-vp" thành "Số: 05/SNV-VP".
- Khi đọc file, dòng cơ quan đầu tiên được coi là cơ quan chủ quản, dòng sau là cơ quan ban hành; hệ thống luôn có cảnh báo để bạn kiểm lại.
- Mọi từ trong file Word gốc phải còn trong kết quả; thiếu từ nào thì có cảnh báo.
- Trong xử lý hàng loạt, mỗi file xử lý độc lập, một file hỏng không làm dừng cả lô; file khác loại với việc đã chọn bị bỏ qua và ghi vào báo cáo.
- Slide có quá nhiều ý được tách thành "Tên slide" và "Tên slide (tiếp)".

## 5. Thông số kỹ thuật

| Mục | Nội dung |
| --- | --- |
| Kiến trúc | Giao diện HTML và JavaScript; máy chủ Python (FastAPI); lõi xử lý python-docx, python-pptx, pypdf, Pillow; không có cơ sở dữ liệu |
| Thiết bị dùng | Máy tính; giao diện co giãn xuống 360 px |
| Trình duyệt | Đã thử Chrome; Edge, Firefox, Safari chưa thử |
| Hiệu năng | Trang chính và danh sách thể thức: 95% dưới 500 ms với 20 yêu cầu đồng thời (đo trên máy dựng, sau khi khởi động) |
| Bảo mật | Không có đăng nhập, chỉ nghe ở 127.0.0.1; dữ liệu không rời máy; file tạm của lô xóa khi tắt ứng dụng |
| Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài |

## 6. Giới hạn đã biết

- Mỗi lần gửi tối đa 500 MB (đổi bằng biến VANBAN_MAX_MB).
- Không có đăng nhập: không đưa lên máy chủ công cộng khi chưa thêm xác thực.
- Các thể thức Đảng (Hướng dẫn 05-HD/VPTW), Đoàn, Công đoàn, Bộ Quốc phòng nạp từ bản tóm tắt, chưa đối chiếu bản gốc; giao diện có dòng cảnh báo, cần đối chiếu lề và cỡ chữ trước khi ban hành.
- Nếu tắt ứng dụng đột ngột (mất điện), file tạm của lô được dọn vào lần tạo lô sau, tối đa sau 6 giờ.
- Chưa thử trên máy Windows trong quá trình nghiệm thu: gói cài đặt Windows được dựng nhưng chưa chạy thử trên Windows.

## 7. Hỗ trợ

Liên hệ tác giả qua ciro4c@gmail.com, kèm ảnh chụp màn hình và tên file gặp lỗi (không gửi file có thông tin mật).
