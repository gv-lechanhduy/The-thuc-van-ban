# Hướng dẫn sử dụng Chuẩn hóa văn bản NĐ 30 và slide v1.0.0

## 1. Bắt đầu

**Mở ứng dụng:** chạy `chay.bat` (Windows). Trình duyệt tự mở trang tại địa chỉ 127.0.0.1 kèm một cửa sổ nhỏ "Ứng dụng đang chạy". Giữ cửa sổ này mở khi dùng; bấm **Thoát** để tắt ứng dụng.

Ứng dụng không có đăng nhập. Trang có bốn thẻ: **Văn bản**, **PDF**, **Slide**, **Xử lý hàng loạt**.

![Trang chính](anh-man-hinh/MH-001_1280.png)

## 2. Chuẩn hóa một văn bản Word

### 2.1 Đưa file Word thô về đúng thể thức

Dùng khi bạn có bản thảo .docx, .txt hoặc PDF có chữ cần đúng thể thức.

1. Ở thẻ **Văn bản**, mục "Bước 1", bấm **Choose File** và chọn file.
2. Bấm **Đọc file và điền form**.
3. Ở mục **Thể thức áp dụng**, chọn thể thức (mặc định "Nghị định 30/2020/NĐ-CP"). Muốn bỏ thành phần nào thì bỏ dấu tích ở thành phần đó.
4. Đọc các dòng cảnh báo màu vàng, rồi sửa các ô trong "Bước 2. Thông tin văn bản", "Nội dung", "Chữ ký và nơi nhận".
5. Bấm **Tạo file Word**. File `.docx` được tải về.

![Form sau khi đọc file](anh-man-hinh/MH-001_da-doc_1280.png)

**Kết quả:** file Word đúng thể thức, mở được trong Word.

**Lưu ý:** hệ thống đoán cơ quan, số, ngày, trích yếu; luôn kiểm các ô có cảnh báo. File .doc cũ cần mở bằng Word và lưu lại thành .docx. Tick "Tải file chuẩn về ngay sau khi đọc" nếu muốn chuyển một lần không cần rà soát.

### 2.2 Dọn ký tự lạ do sao chép

1. Giữ dấu tích "Tự dọn ký tự lạ do sao chép tạo ra" khi đọc file, hoặc bấm **Dò ký tự lạ do sao chép tạo ra** ở mục Nội dung.
2. Xem danh sách chỗ bất thường, bấm **Dọn tự động** để làm sạch.

### 2.3 Thêm chữ ký tay và con dấu

1. Mở mục **Chữ ký tay và con dấu (tùy chọn)**.
2. Chọn ảnh PNG hoặc JPEG của chữ ký, của con dấu; chỉnh kích thước, độ đậm nếu cần.
3. Bấm **Tạo file Word**.

## 3. Xử lý PDF

1. Mở thẻ **PDF**. Ở "Bước 1", chọn file PDF và bấm **Phân tích PDF**.
2. "Bước 2. Dấu trang": bấm **Điền gợi ý theo thể thức** hoặc **Điền dấu trang hiện có**, sửa danh sách nếu cần.
3. "Bước 3" đến "Bước 5": thêm watermark chữ hoặc hình, chữ ký và con dấu, đánh số trang nếu muốn.
4. Bấm **Xử lý và tải PDF**.

![Thẻ PDF](anh-man-hinh/MH-002_1280.png)

**Kết quả:** file PDF mới được tải về. **Lưu ý:** PDF dạng ảnh quét (không có chữ) không đọc được nội dung để gợi ý dấu trang; hãy nhập dấu trang tay.

## 4. Chuẩn hóa slide

1. Mở thẻ **Slide**, chọn file `.pptx`.
2. Chọn kiểu slide, điền tên bài, giảng viên, đơn vị.
3. Bấm **Kiểm tra theo chuẩn và sửa tiêu đề** để xem slide nào chưa đạt và sửa tiêu đề từng slide.
4. Bấm **Chuyển thành slide chuẩn**. File `slide-chuan.pptx` được tải về.

![Thẻ Slide](anh-man-hinh/MH-003_1280.png)

**Kết quả:** bộ slide có mở đầu, mục lục, số trang; slide quá dài được tách thành "(tiếp)". File .ppt cũ cần lưu lại thành .pptx.

## 5. Xử lý hàng loạt

1. Mở thẻ **Xử lý hàng loạt**.
2. "Bước 1": chọn một việc (Word, PDF hoặc PowerPoint). Mỗi lần chạy chỉ làm một việc.
3. "Bước 2": chọn nhiều file hoặc cả thư mục. "Bước 3": chọn tùy chọn.
4. Bấm **Bắt đầu xử lý**, chờ bảng kết quả hiện đủ.
5. Bấm **Tải tất cả (ZIP kèm BAO-CAO.csv)**.

![Xử lý hàng loạt](anh-man-hinh/MH-004_1280.png)

**Kết quả:** một file ZIP gồm các file đã xử lý và BAO-CAO.csv ghi trạng thái từng file (ok, cần rà soát, bỏ qua, lỗi).

## 6. Câu hỏi thường gặp

| Câu hỏi | Trả lời |
| --- | --- |
| Dữ liệu của tôi có gửi ra ngoài không? | Không. Mọi xử lý diễn ra trên máy bạn. Bản web trên GitHub Pages chỉ tải bộ chạy Python về trình duyệt lần đầu |
| Vì sao có cảnh báo màu vàng? | Hệ thống đoán chỗ chưa chắc chắn; hãy so lại với file gốc |
| Chọn thể thức nào? | Văn bản cơ quan nhà nước dùng "Nghị định 30/2020/NĐ-CP"; doanh nghiệp, giáo dục, Đảng, Đoàn, Công đoàn có thể thức riêng |
| Thể thức nào cần kiểm tra thêm? | Đảng, Đoàn, Công đoàn, Bộ Quốc phòng: giao diện có dòng "LƯU Ý", hãy đối chiếu lề và cỡ chữ với văn bản gốc |
| Kết quả lưu ở đâu? | Trình duyệt tải về thư mục Tải xuống của bạn |

## 7. Thông báo lỗi và cách xử lý

| Thông báo | Nghĩa là | Cách xử lý |
| --- | --- | --- |
| Chưa nhận được nội dung file. | File rỗng hoặc chưa chọn | Chọn lại file |
| Không đọc được file (có thể bị hỏng hoặc đặt mật khẩu). | File hỏng hoặc có mật khẩu | Mở bằng phần mềm gốc, bỏ mật khẩu, lưu lại rồi thử lại |
| File .doc cũ chưa đọc được. | Định dạng Word cũ | Mở bằng Word, Lưu thành .docx |
| File .ppt cũ chưa đọc được. | Định dạng PowerPoint cũ | Mở bằng PowerPoint, Lưu thành .pptx |
| PDF không có lớp chữ (dạng ảnh/scan) nên không trích được nội dung. | PDF là ảnh quét | Dùng thẻ PDF để gắn dấu trang, watermark, chữ ký; nhập nội dung tay |
| Chỉ nhận file .docx, .pdf hoặc .txt | Chọn sai loại file | Chọn đúng loại; PowerPoint dùng thẻ Slide |
| File quá lớn (tối đa 500 MB). | Vượt giới hạn | Chia nhỏ file hoặc nhờ quản trị tăng VANBAN_MAX_MB |
| Không tìm thấy lô này (có thể đã hết hạn). Hãy chạy lại. | Lô đã bị xóa | Chạy lại xử lý hàng loạt |

## 8. Hỗ trợ

Liên hệ ciro4c@gmail.com, gửi kèm ảnh chụp màn hình và thông báo lỗi (không gửi file có thông tin mật).
