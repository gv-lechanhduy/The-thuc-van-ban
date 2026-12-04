# C0. Phiếu hiện trạng · Chuẩn hóa văn bản NĐ 30 và slide (VBND30) · 02/12/2026

## 1. Tóm tắt

- Ứng dụng web chạy trên máy cá nhân (hoặc trình duyệt qua GitHub Pages): đưa file Word, TXT, PDF, PowerPoint thô vào, nhận về văn bản đúng thể thức, PDF có dấu trang, chữ ký, mộc, slide chuẩn. Không dùng trí tuệ nhân tạo, không gửi dữ liệu ra ngoài máy.
- Quy mô: 10 câu chuyện người dùng (CC), 4 màn hình (bốn tab trên một trang), 16 điểm gọi API, 9 giải thuật, 15 profile (8 thể thức văn bản, 7 kiểu slide), khoảng 5.400 dòng Python.
- Không có CSDL, không có tài khoản. Dữ liệu duy nhất là thư mục tạm của lô xử lý hàng loạt.
- Chất lượng khi nhận: 0 test, thư viện chưa khóa phiên bản, 8 chỗ code thừa. Ứng dụng chạy đúng khi thử tay và thử qua API.
- Chất lượng sau tiếp nhận (cùng một mã nguồn, đã sửa các chỗ nhỏ): 39/39 test đạt, độ phủ 80,1%, kiểm tra code 0 lỗi, 0 lỗ hổng thư viện, 0 mục dọn code chặn.

## 2. Thành phần dựng lại từ code

| Lớp | Công nghệ | Thư mục |
| --- | --- | --- |
| Front-end | HTML và JavaScript thuần, pdf.js | app/static |
| Back-end | Python, FastAPI, uvicorn | app |
| Lõi xử lý | python-docx, python-pptx, pypdf, Pillow, PyYAML | app |
| Chạy cục bộ | tkinter, PyInstaller | chay_app.py |
| Bản web | Pyodide 0.27.7 trên GitHub Pages | scripts |

```mermaid
flowchart LR
  ND[Người dùng] --> FE[Giao diện]
  FE -->|fetch /api| BR{bridge.js}
  BR -->|có máy chủ| BE[FastAPI]
  BR -->|bản web| PY[Pyodide]
  BE --> CORE[api_core]
  PY --> CORE
  CORE --> T[(Thư mục tạm của lô)]
```

## 3. Tính năng đã có

| CC | Tính năng | Màn hình |
| --- | --- | --- |
| CC-001 | Đọc file Word, TXT, PDF có chữ, điền form, đối chiếu mọi từ gốc | MH-001 |
| CC-002 | Dựng file Word đúng thể thức | MH-001 |
| CC-003 | Rà soát form theo thể thức | MH-001 |
| CC-004 | Dò và dọn ký tự lạ | MH-001 |
| CC-005 | Xử lý PDF: dấu trang, watermark, ký, mộc, số trang, lưu dạng ảnh | MH-002 |
| CC-006 | Phân tích tuân thủ slide | MH-003 |
| CC-007 | Chuẩn hóa slide | MH-003 |
| CC-008 | Xử lý hàng loạt, xuất ZIP kèm báo cáo | MH-004 |
| CC-009 | Chọn thể thức, kiểu slide, tùy chỉnh trình bày | MH-001 đến MH-003 |
| CC-010 | Chạy cục bộ và chạy trên trình duyệt | MH-001 |

## 4. Quy tắc suy ra từ code, kèm ví dụ theo đúng kết quả code đang trả

| Mã | Quy tắc | Ví dụ | Vị trí code |
| --- | --- | --- | --- |
| QT-001 | Ngày nhỏ hơn 10 và tháng 1, 2 ghi thêm số 0 | 05/01/2024 → "ngày 05 tháng 01 năm 2024"; 05/03/2024 → "ngày 05 tháng 3 năm 2024" | app/renderers/cong_van.py:format_ngay |
| QT-002 | Số nhỏ hơn 10 ghi hai chữ số, ký hiệu viết hoa | Số 5, "snv-vp" → "Số: 05/SNV-VP" | app/renderers/cong_van.py:format_so_ky_hieu |
| QT-003 | Dòng đầu là cơ quan chủ quản, dòng sau là cơ quan ban hành, kèm cảnh báo | "UBND TỈNH ABC" rồi "SỞ NỘI VỤ" → chủ quản là UBND, ban hành là Sở Nội vụ | app/importers/phan_tich.py:phan_tich |
| QT-005 | Lô lưu ở thư mục tạm, xóa sau 6 giờ, chỉ dọn khi có lô mới được tạo | Lô cũ 7 giờ bị xóa khi tạo lô kế tiếp | app/lo.py:don_dep |
| QT-006 | File khác loại với việc đã chọn bị bỏ qua, không tính lỗi | Lô Word nhận file .pptx → trạng thái bo_qua | app/lo.py:xu_ly_tep |
| QT-007 | Giới hạn mỗi lần gửi 500 MB | Gửi quá giới hạn → mã 413 | app/main.py |
| QT-008 | Tên file trong lô được làm sạch, trùng tên thêm số | "../../etc/x.docx" → "etc/x-chuan.docx"; a.docx hai lần → "a-chuan.docx", "a-chuan (2).docx" | app/lo.py:sach_duong_dan |
| QT-009 | Slide tách khi quá nhiều ý | 12 ý trong một slide → "Dài" và "Dài (tiếp)" | app/renderers/slide_hoc_thuat.py:dung_slide |

## 5. Vấn đề phát hiện

| Mã | Mức | Vấn đề | Tình trạng |
| --- | --- | --- | --- |
| LOI-005 | S3 | Tệp render.yaml triển khai ứng dụng công khai, không đăng nhập; lô file nằm chung thư mục tạm, ai biết mã lô (12 ký tự ngẫu nhiên) đều tải được | Đã sửa: bỏ render.yaml, README ghi rõ chỉ chạy cục bộ |
| LOI-001 | S3 | Không có test nào | Đã sửa (39 test) |
| LOI-003 | S3 | Nạp cả thân yêu cầu rồi mới kiểm giới hạn 500 MB | Đã sửa |
| LOI-008 | S3 | Mọi công văn có "V/v" đều hiện cảnh báo sai "có 2 từ không thấy trong kết quả (ví dụ: v)" | Đã sửa, có test |
| LOI-006 | S4 | Thư mục lô chỉ được dọn khi có người tạo lô mới | Đã sửa: xóa hết lô khi tắt ứng dụng cục bộ |
| LOI-002 | S4 | Biến, import, hàm không dùng | Đã sửa |
| LOI-004 | S4 | Chưa khóa phiên bản thư viện | Đã sửa (requirements.lock) |
| LOI-007 | S4 | README nhắc thư mục không có trong gói | Đã sửa |
| CH-03 | S3 | Profile Đảng (Hướng dẫn 05-HD/VPTW 2026), Đoàn, Công đoàn, BQP nạp từ bản tóm tắt, chưa đối chiếu bản gốc; lề, cỡ chữ có thể sai | Đã có cảnh báo trên giao diện; việc đối chiếu bản gốc vẫn mở |

## 6. Câu hỏi cần quyết

| Mã câu | Câu hỏi | Đề xuất và lý do |
| --- | --- | --- |
| C0-01 | QT-001: 05/01/2024 ra "ngày 05 tháng 01 năm 2024", 05/03/2024 ra "ngày 05 tháng 3 năm 2024" (tháng 3 không thêm số 0). Đúng ý chưa? | Giữ nguyên: đúng quy định tại Nghị định 30 (ngày nhỏ hơn 10, tháng 1 và 2 thêm 0) |
| C0-02 | QT-003: khi file chỉ có hai dòng cơ quan, dòng đầu là cơ quan chủ quản. Với đơn vị không có cơ quan chủ quản, người dùng phải tự xóa ô chủ quản. Đúng ý chưa? | Giữ nguyên, vì đã có cảnh báo màu vàng nhắc kiểm |
| C0-03 | LOI-005: render.yaml triển khai công khai không có đăng nhập. Anh/chị có định triển khai thật không? | Nếu không: bỏ render.yaml và ghi trong README rằng chỉ chạy cục bộ hoặc GitHub Pages (Pyodide, dữ liệu không rời máy). Nếu có: thêm đăng nhập trước khi dùng thật |
| C0-04 | LOI-006: lô cũ hiện chỉ bị xóa khi có người tạo lô mới. Có cần dọn định kỳ và dọn khi tắt ứng dụng không? | Dọn thêm khi tắt ứng dụng cục bộ; không đổi gì khác |
| C0-05 | CH-03: ba profile chưa đối chiếu bản gốc. Ai đối chiếu, khi nào? | Trước mắt hiện dòng cảnh báo "chưa đối chiếu bản gốc" ngay trên giao diện khi chọn các profile này; đối chiếu sau |
| C0-06 | Phần nào được phép sửa sâu, phần nào giữ nguyên? | Giữ nguyên lõi nhận diện và dựng văn bản, slide (đã chạy đúng trên mọi thể thức thử); chỉ sửa khi có lỗi cụ thể, mỗi lần kèm test |
| C0-07 | Thứ tự xử lý | LOI-005 trước, rồi CH-03, rồi LOI-006 |

Đã tự quyết, để anh/chị biết:
- Tác giả và chủ bản quyền Thevancorp-1801808400, giấy phép Độc quyền (theo LICENSE.txt và mã nguồn hiện có), đã được đồng ý.
- Email đứng tên commit: ciro4c@gmail.com (CH-01).
- Quy tắc kiểm tra code mở rộng được ghi lý do trong ruff.toml (bắt lỗi rộng là chủ ý vì file người dùng có thể hỏng).
- Chưa đo hiệu năng và chưa chụp ảnh trên Firefox, Safari; chưa có phiếu UAT.

## 7. Quyết định

| Mã câu | Câu hỏi | Đề xuất | Chủ dự án chọn | Ngày |
| --- | --- | --- | --- | --- |
| C0-00 | Tác giả, giấy phép, chủ bản quyền như trong mã hiện có | Giữ nguyên | Đồng ý | 02/12/2026 |
| C0-01 | QT-001 | Giữ nguyên | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-02 | QT-003 | Giữ nguyên | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-03 | LOI-005 | Bỏ render.yaml nếu không triển khai thật | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-04 | LOI-006 | Dọn khi tắt ứng dụng | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-05 | CH-03 | Hiện cảnh báo trên giao diện | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-06 | Phạm vi sửa sâu | Giữ lõi | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
| C0-07 | Thứ tự | LOI-005, CH-03, LOI-006 | Theo đề xuất, đồng ý cả phiếu | 02/12/2026 |
