# Hướng dẫn cài đặt và vận hành Chuẩn hóa văn bản NĐ 30 và slide v1.0.0

## 1. Tổng quan hệ thống

```mermaid
flowchart LR
  ND[Trình duyệt] -->|HTTP 127.0.0.1| BE[FastAPI trong chay_app.py]
  BE --> CORE[Lõi xử lý Word, PDF, slide]
  CORE --> T[(Thư mục tạm của lô)]
```

| Thành phần | Chạy ở | Cổng / địa chỉ |
| --- | --- | --- |
| Máy chủ và lõi xử lý | Máy người dùng | 127.0.0.1, cổng trống đầu tiên từ 8000 đến 8010 |
| Giao diện | Trình duyệt trên cùng máy | Mở tự động |
| Thư mục tạm của lô | Thư mục tạm của hệ điều hành, tên vanban-nd30-lo | Không có |

## 2. Yêu cầu hệ thống

| Mục | Tối thiểu |
| --- | --- |
| Máy | Windows 10 trở lên (hoặc Linux, macOS), RAM 4 GB, ổ đĩa trống 500 MB |
| Phần mềm | Python 3.13 (trình cài báo rõ nếu thiếu) và trình duyệt Chrome hoặc Edge bản mới |
| Mạng | Không cần khi dùng; không mở cổng ra ngoài |

## 3. Cài đặt mới

Ứng dụng mang thư viện riêng, cài vào thư mục riêng; không cần mạng, không đổi thư viện đang có trên máy.

1. Giải nén `vbnd30-1.0.0.zip` (trong thư mục 4-goi-cai-dat của gói bàn giao) vào một thư mục bất kỳ.
2. Chạy `cai-dat.bat` (Windows) hoặc `sh cai-dat.sh` (Linux, macOS). Thư mục cài mặc định: `%LOCALAPPDATA%\vbnd30` (Windows) hoặc `~/.local/share/vbnd30`. Thiếu Python 3.13 thì trình cài báo cần cài gì.
3. Mở ứng dụng: `chay.bat` hoặc `sh chay.sh`.

Kiểm sau cài: trình cài tự chạy `python -c "import app.main"`; không đạt thì không chuyển sang bản mới.

## 4. Cấu hình

| Biến môi trường | Ý nghĩa | Ví dụ | Bắt buộc |
| --- | --- | --- | --- |
| VANBAN_MAX_MB | Dung lượng tối đa mỗi lần gửi (MB) | 500 | Không |

## 5. Vận hành hằng ngày

- **Khởi động:** `chay.bat`. **Dừng:** bấm **Thoát** ở cửa sổ nhỏ (thư mục tạm của lô được xóa khi thoát).
- **Xem nhật ký:** ứng dụng không ghi nhật ký nội dung văn bản; lỗi hiện trên giao diện.
- **Giám sát:** không có; ứng dụng chạy theo phiên của người dùng.
- **Tài khoản quản trị:** không có; ứng dụng không dùng tài khoản.

## 6. Sao lưu và khôi phục

Không áp dụng: ứng dụng không lưu dữ liệu người dùng lâu dài. Cấu hình xuất ra file bằng nút **Lưu cấu hình ra file** do người dùng tự giữ. Khôi phục máy: cài lại từ gói.

## 7. Nâng cấp và lùi bản

1. **Cập nhật:** chạy `cap-nhat.bat` kèm đường dẫn tới gói mới (hoặc `sh cap-nhat.sh` kèm đường dẫn đó). Gói được kiểm SHA-256, cài cạnh bản đang dùng, chỉ chuyển sang khi lệnh kiểm đạt; không đạt thì vẫn dùng bản cũ.
2. **Quay lại bản trước:** `quay-lai.bat` (hoặc `sh quay-lai.sh`); giữ một bản trước.
3. **Gỡ cài đặt:** `go-cai-dat.bat --dong-y` (hoặc `sh go-cai-dat.sh --dong-y`); xóa thư mục cài, không để lại gì trong hệ thống.

Phiên bản 1.0.0 là bản đầu nên chưa thử cập nhật từ bản cũ.

## 8. Sự cố thường gặp

| Hiện tượng | Nguyên nhân | Xử lý |
| --- | --- | --- |
| Không tìm được cổng trống (8000-8010) | Đã có bản khác đang chạy | Đóng bản đang chạy rồi mở lại |
| Trình cài báo cần Python 3.13 | Máy chưa có đúng bản Python | Cài Python 3.13 rồi chạy lại cai-dat |
| Windows SmartScreen cảnh báo khi chạy .exe | File .exe chưa ký số | Chọn More info rồi Run anyway |
| Trang không mở | Trình duyệt chưa tự mở | Mở thủ công địa chỉ hiện trong cửa sổ nhỏ |
| Hiện "File quá lớn" | Vượt 500 MB | Đặt VANBAN_MAX_MB lớn hơn rồi chạy lại |

## 9. Liên hệ kỹ thuật

ciro4c@gmail.com, kèm thông báo lỗi và hệ điều hành đang dùng.

**Ghi chú nghiệm thu:** các lệnh `sh cai-dat.sh`, cập nhật, gỡ đã được thử trên Linux. Các tệp `.bat` cho Windows chưa được thử trên máy Windows; hãy chạy thử một lần trước khi phát hành.
