# Hồ sơ sản xuất – Chuẩn hóa văn bản NĐ 30 và slide v1.0.0

**VBND30 v1.0.0 · commit `d4cab76` · 02/12/2026 — ĐẠT, cho phép phát hành.** 10/10 câu chuyện đạt (10 tiếp nhận), 43/43 ca kiểm thử đạt, 0 lỗi S1/S2 còn mở.

Tác giả: © 2026 Thevancorp-1801808400 · Giấy phép: LicenseRef-Proprietary, chủ bản quyền Thevancorp-1801808400

Gói bằng chứng: `bang-chung-v1.0.0.zip` · mã băm SHA-256 `cdb761fd796ede0031ea8edfdad1cda214e9282d75d18f32f7f1240060f4d5a4` (dấu vân tay của gói: tính lại bằng `sha256sum` hoặc `certutil -hashfile <file> SHA256`; khác một ký tự là gói đã bị sửa sau khi ký)

Xác nhận trong quá trình: C0 02/12/2026 · C4 02/12/2026

**Thiết kế đủ và khớp với code.**

## Bộ tài liệu

Mỗi tài liệu dưới đây lấy từ hồ sơ thiết kế và được đối chiếu với code thật của commit trên. Cột Thiết kế cho biết tài liệu đã đủ và khớp code chưa; kết quả đo (test, hiệu năng, bảo mật, UAT) nằm ở mục 13 và 15.

| Tài liệu | Trong hồ sơ | Thiết kế |
| --- | --- | --- |
| BRD – Yêu cầu kinh doanh | Mục 1 | Đủ, khớp code |
| SRS – Đặc tả yêu cầu, gồm JTBD | Mục 2 | Đủ, khớp code |
| UX – Trải nghiệm | Mục 3 | Đủ, khớp code |
| UI – Giao diện | Mục 4 | Đủ, khớp code |
| HLD – Kiến trúc tổng thể | Mục 5 | Đủ, khớp code |
| Auth – Xác thực và phân quyền | Mục 6 | Đủ, khớp code |
| ERD – Dữ liệu | Mục 7 | Đủ, khớp code |
| API spec | Mục 8 | Đủ, khớp code |
| DFD – Luồng dữ liệu | Mục 9 | Đủ, khớp code |
| LLD – Thiết kế chi tiết | Mục 10 | Đủ, khớp code |
| Logic nghiệp vụ | Mục 11 | Đủ, khớp code |
| Giải thuật | Mục 12 | Đủ, khớp code |
| Kiểm thử | Mục 13 | Đủ, khớp code |
| Bảo mật, vận hành, cấu hình | Mục 14 | Đủ, khớp code |

## 1. BRD – Yêu cầu kinh doanh

### 1.1 Bối cảnh

Văn thư và nhân viên văn phòng thường nhận hoặc soạn văn bản Word, PDF và slide PowerPoint "thô": sai thể thức Nghị định 30/2020/NĐ-CP (quốc hiệu, tiêu ngữ, số ký hiệu, lề, cỡ chữ, nơi nhận), slide dài chữ, thiếu mục lục và số trang. Chỉnh tay mỗi văn bản mất nhiều phút, dễ sót lỗi và khó đồng nhất giữa nhiều người soạn. Văn bản hành chính còn chứa thông tin nội bộ nên không muốn tải lên dịch vụ trực tuyến hay đưa cho công cụ bên ngoài. Số liệu đo thời gian chỉnh tay và số lỗi hiện nay chưa có (xem CH-02).

### 1.2 Mục tiêu và ngưỡng dừng

| Mã | Chỉ số | Hiện tại | Cần đạt | Thời hạn | Ngưỡng dừng |
| --- | --- | --- | --- | --- | --- |
| MT-01 | Thời gian từ file thô đến văn bản đúng thể thức | Chưa đo (chỉnh tay) | Dưới 2 phút mỗi văn bản, gồm cả rà soát | Chưa đặt | Chưa đặt |
| MT-02 | Dữ liệu người dùng gửi ra ngoài máy | 0 byte | 0 byte (trừ lần đầu tải bộ chạy Python ở bản web) | Liên tục | Có dữ liệu rời máy thì dừng và xử lý ngay |

### 1.3 Phạm vi

| Mã | Hạng mục | Bản đầu |
| --- | --- | --- |
| HM-01 | Chuẩn hóa văn bản Word, TXT, PDF có chữ theo thể thức (NĐ 30, doanh nghiệp, giáo dục, Đảng, Đoàn, Công đoàn, BQP) | Trong |
| HM-02 | Xử lý PDF: dấu trang, watermark, chữ ký, mộc, đánh số trang, lưu dạng ảnh | Trong |
| HM-03 | Chuẩn hóa slide PowerPoint theo các kiểu slide (chuẩn, học thuật, báo cáo, thuyết trình, bán hàng, action) | Trong |
| HM-04 | Xử lý hàng loạt nhiều file hoặc cả thư mục, xuất ZIP kèm báo cáo | Trong |
| HM-05 | Chạy trên máy cá nhân (Python hoặc .exe) và trên GitHub Pages bằng Pyodide | Trong |
| HM-06 | Tài khoản, đăng nhập, lưu lịch sử văn bản trên máy chủ | Ngoài (đợt sau) |
| HM-07 | Đọc file .doc, .ppt cũ và PDF dạng ảnh (OCR) | Ngoài (đợt sau) |

### 1.4 Ràng buộc

- Văn bản hành chính theo Nghị định 30/2020/NĐ-CP, Phụ lục I; các thể thức khác theo văn bản ghi trong từng profile.
- Không dùng trí tuệ nhân tạo, không cần mạng sau khi cài (bản web cần mạng lần đầu để tải Pyodide từ cdn.jsdelivr.net).
- Chạy Windows là chính (CHAY.bat, BUILD_EXE.bat); Python 3.10 trở lên.
- Điều khoản bản quyền: bảo lưu mọi quyền, không sửa chữ ký tác giả (LICENSE.txt, app/ban_quyen.py).

## 2. SRS – Đặc tả yêu cầu

### 2.1 Việc người dùng cần làm (JTBD)

Mỗi việc là lý do người dùng cần phần mềm: khi nào, muốn xong việc gì, để được gì, đo bằng chỉ số nào. Mọi yêu cầu bên dưới phục vụ ít nhất một việc ở đây.

| Mã | Ai | Khi (tình huống) | Tôi muốn (việc cần xong) | Để (kết quả mong muốn) | Hiện làm thế nào, vướng gì | Đo thành công |
| --- | --- | --- | --- | --- | --- | --- |
| JB-001 | Văn thư cơ quan | Nhận bản thảo Word từ phòng chuyên môn trước giờ ban hành | Đưa bản thảo về đúng thể thức văn bản hành chính | Ký ban hành ngay, không bị trả lại vì sai thể thức | Chỉnh tay từng mục trong Word, mất 10 đến 20 phút, hay sót lề và nơi nhận | Số lỗi thể thức còn lại: chưa đo → 0 lỗi cảnh báo đỏ |
| JB-002 | Nhân viên doanh nghiệp, nhà trường | Cần gửi văn bản nội bộ hoặc ra ngoài trông chuẩn mực | Soạn nhanh văn bản theo mẫu của tổ chức mình | Văn bản đồng nhất giữa nhiều người soạn | Mỗi người tự định dạng một kiểu | Dùng chung một profile cho cả đơn vị |
| JB-003 | Văn thư | Có file PDF cần ban hành hoặc lưu trữ | Gắn dấu trang, watermark, chữ ký, mộc, số trang vào PDF | PDF dùng được ngay, dễ tra cứu | Dùng phần mềm PDF riêng, nhiều bước, mất 15 phút | Một lần xử lý, dưới 2 phút |
| JB-004 | Giảng viên, người thuyết trình | Có file PowerPoint thô sát giờ trình bày | Biến nó thành slide gọn, đúng chuẩn học thuật | Người nghe đọc được, không tràn chữ | Cắt chữ, căn lề, đánh số tay từng slide | Số slide vi phạm chuẩn: chưa đo → 0 lỗi |
| JB-005 | Văn thư, trợ lý | Có hàng chục file cần xử lý cùng kiểu | Xử lý cả lô và nhận về một gói kèm báo cáo | Không phải làm từng file | Làm lần lượt từng file | Một lần chạy cho cả thư mục |
| JB-006 | Người dùng máy không cài được phần mềm | Dùng máy công cộng hoặc máy bị khóa quyền | Dùng được công cụ mà không cài gì | Vẫn chuẩn hóa được văn bản | Không có cách thay thế | Mở trang web là dùng được |

### 2.2 Yêu cầu chức năng

| Mã | Yêu cầu | JTBD | HM | Ưu tiên | Tiêu chí nghiệm thu |
| --- | --- | --- | --- | --- | --- |
| YC-001 | Đọc file Word, TXT hoặc PDF có chữ và tự điền các ô của form (cơ quan, số, ngày, trích yếu, kính gửi, nội dung, chữ ký, nơi nhận) | JB-001 | HM-01 | Must | File mẫu cho đủ các trường; có cảnh báo khi phải đoán |
| YC-002 | Dựng file Word đúng thể thức theo profile đã chọn | JB-001; JB-002 | HM-01 | Must | File mở được trong Word; lề, cỡ chữ, vị trí các thành phần đúng profile |
| YC-003 | Rà soát thông tin nhập theo thể thức và báo chỗ thiếu hoặc sai | JB-001 | HM-01 | Should | Báo đúng mục thiếu theo từng profile |
| YC-004 | Dò và dọn ký tự lạ do sao chép hoặc dán từ chat | JB-001 | HM-01 | Should | Ký tự điều khiển, khoảng trắng lạ được liệt kê và dọn theo lựa chọn |
| YC-005 | Xử lý PDF: dấu trang, watermark chữ hoặc hình, chữ ký và mộc, số trang, lưu dạng ảnh | JB-003 | HM-02 | Must | PDF kết quả mở được, số trang không đổi ngoài ý muốn |
| YC-006 | Phân tích và chuẩn hóa slide theo kiểu đã chọn, báo cáo tuân thủ sau khi chuẩn hóa | JB-004 | HM-03 | Must | File mới có slide mở đầu, mục lục, số slide; slide dài được tách |
| YC-007 | Xử lý hàng loạt, một file lỗi không dừng cả lô, trả ZIP kèm BAO-CAO.csv | JB-005 | HM-04 | Must | Lô lẫn file hỏng vẫn ra ZIP; tên file ra không thoát khỏi thư mục kết quả |
| YC-008 | Chọn thể thức hoặc kiểu slide, bật tắt từng thành phần, tùy chỉnh trình bày | JB-001; JB-002; JB-004 | HM-01; HM-03 | Must | Mọi profile đọc được và áp dụng được |
| YC-009 | Chạy cục bộ không cần mạng và chạy được trên trình duyệt không cài gì | JB-006 | HM-05 | Must | Cùng giao diện ở hai chế độ; không lỗi console |

### 2.3 Câu chuyện: làm gì, làm thế nào, đạt khi nào, kết quả

| Mã | Làm gì | Làm thế nào (điểm then chốt) | Đạt khi | Kết quả |
| --- | --- | --- | --- | --- |
| CC-001 (tiếp nhận) | Đọc file thô điền form (JB-001; YC-001) | Đọc từng dòng, dò khối đầu, khối ký, đối chiếu từ gốc | Giả sử file Word có cơ quan, số, ngày, nơi nhận; Khi đọc file; Thì các ô form được điền và cảnh báo chỗ đoán | 3/3 Đạt (LOI-001, LOI-008 đã sửa) |
| CC-002 (tiếp nhận) | Dựng Word đúng thể thức (JB-001; JB-002; YC-002) | Dựng bằng python-docx theo profile | Giả sử form đủ trường; Khi tạo file; Thì nhận file .docx mở được, đúng lề và thành phần | 3/3 Đạt (LOI-002 đã sửa) |
| CC-003 (tiếp nhận) | Rà soát form (JB-001; YC-003) | Kiểm theo thành phần bật của profile | Giả sử form thiếu cơ quan ban hành; Khi rà soát; Thì báo đúng mục thiếu | 1/1 Đạt |
| CC-004 (tiếp nhận) | Dò ký tự lạ (JB-001; YC-004) | Bảng loại ký tự và chế độ gốc hoặc form | Giả sử văn bản có ký tự vô hình; Khi dò; Thì liệt kê và dọn theo tùy chọn | 1/1 Đạt |
| CC-005 (tiếp nhận) | Xử lý PDF (JB-003; YC-005) | pypdf ghép lớp ảnh và chữ | Giả sử PDF hợp lệ; Khi xử lý; Thì nhận PDF mới mở được | 2/2 Đạt |
| CC-006 (tiếp nhận) | Phân tích slide (JB-004; YC-006) | Chấm theo ngưỡng profile | Giả sử file pptx hợp lệ; Khi phân tích; Thì nhận bảng đạt, cảnh báo, lỗi | 1/1 Đạt |
| CC-007 (tiếp nhận) | Chuẩn hóa slide (JB-004; YC-006) | Dựng lại bằng python-pptx và tách slide dài | Giả sử file pptx hợp lệ; Khi chuẩn hóa; Thì nhận file có mở đầu, mục lục, số slide | 1/1 Đạt |
| CC-008 (tiếp nhận) | Xử lý hàng loạt (JB-005; YC-007) | Mỗi file độc lập, tên file làm sạch | Giả sử lô có file tốt và file hỏng; Khi xử lý; Thì ra ZIP kèm báo cáo, file hỏng ghi lỗi | 5/5 Đạt (LOI-003, LOI-005, LOI-006 đã sửa) |
| CC-009 (tiếp nhận) | Chọn thể thức và tùy chỉnh (JB-001; JB-002; JB-004; YC-008) | Profile YAML kế thừa | Giả sử có 15 profile; Khi chọn; Thì mọi profile đọc được | 2/2 Đạt (LOI-004, LOI-007 đã sửa) |
| CC-010 (tiếp nhận) | Chạy cục bộ và web (JB-006; YC-009) | Cầu nối bridge.js chọn máy chủ hay Pyodide | Giả sử máy chủ chạy; Khi mở trang chủ; Thì thấy giao diện đủ bốn tab | 2/2 Đạt |

### 2.4 Luồng nghiệp vụ

**WF-001 Chuẩn hóa một văn bản Word**

```mermaid
flowchart LR
  A[Chọn file Word thô] --> B[Đọc file và điền form]
  B --> C{Có cảnh báo?}
  C -- Có --> D[Rà soát, sửa ô]
  C -- Không --> E[Tạo file Word]
  D --> E
  E --> F[Tải file chuẩn]
```

**WF-002 Xử lý PDF**

```mermaid
flowchart LR
  A[Chọn PDF] --> B[Phân tích]
  B --> C[Chọn dấu trang, watermark, ký, mộc, số trang]
  C --> D[Xử lý]
  D --> E[Tải PDF kết quả]
```

**WF-003 Chuẩn hóa slide**

```mermaid
flowchart LR
  A[Chọn file PowerPoint] --> B[Phân tích, xem kiểm tra tuân thủ]
  B --> C[Điền tên bài, giảng viên, đơn vị, kiểu slide]
  C --> D[Chuyển thành slide chuẩn]
  D --> E[Tải slide-chuan.pptx]
```

**WF-004 Xử lý hàng loạt**

```mermaid
flowchart LR
  A[Chọn việc: Word, PDF hoặc slide] --> B[Chọn file hoặc thư mục]
  B --> C[Tạo lô]
  C --> D[Gửi từng file]
  D --> E{File xử lý được?}
  E -- Có --> F[Ghi kết quả]
  E -- Không --> G[Ghi lỗi vào báo cáo]
  F --> H[Tải ZIP]
  G --> H
```


### 2.5 Yêu cầu phi chức năng

| Mã | Tiêu chí | Chỉ tiêu | Cách đo |
| --- | --- | --- | --- |
| PC-HN | Hiệu năng | 95% dưới 500 ms với 20 yêu cầu đồng thời (trang chính và danh sách thể thức) | do_bang_chung hieu-nang |
| PC-BM | Bảo mật | 0 lỗ hổng mức cao; dữ liệu người dùng không rời máy (kiểm ở UAT B1, B3); giới hạn 500 MB mỗi lần gửi, đổi bằng VANBAN_MAX_MB (test KT-003) | do_bang_chung bao-mat và phiếu UAT |
| PC-SL | Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài | Không áp dụng |
| PC-TD | Trình duyệt | Mọi màn hình mở được, không lỗi, trên Chrome; Edge bản mới dùng cùng nhân Chromium | do_bang_chung anh (Chromium) |

## 3. UX – Trải nghiệm người dùng

**Luồng người dùng**

```mermaid
flowchart LR
  A[MH-001 Văn bản] -->|bấm tab PDF| B[MH-002 PDF]
  A -->|bấm tab Slide| C[MH-003 Slide]
  A -->|bấm tab Xử lý hàng loạt| D[MH-004 Xử lý hàng loạt]
  B -->|lỗi| B
  C -->|lỗi| C
  D -->|lỗi| D
```

**Bản đồ màn hình**

```mermaid
flowchart LR
  MH1[MH-001 Văn bản] --- MH2[MH-002 PDF]
  MH2 --- MH3[MH-003 Slide]
  MH3 --- MH4[MH-004 Xử lý hàng loạt]
```

**Năm trạng thái của mỗi màn hình (chữ người dùng thấy)**

| Màn hình | Bình thường | Đang tải | Rỗng | Lỗi | Không có quyền |
| --- | --- | --- | --- | --- | --- |
| MH-001 Văn bản | Form điền sẵn thông tin đọc được kèm cảnh báo màu vàng | Nút bị khóa, dòng "Đang xử lý..." | Form trống, gợi ý chọn file Word hoặc nhập tay | Dòng đỏ nêu lý do (file hỏng, sai đuôi) và cách sửa: lưu lại thành .docx | Không áp dụng (một vai trò) |
| MH-002 PDF | Kết quả phân tích và các bước gắn dấu trang, watermark | Nút khóa, dòng "Đang xử lý..." | Chưa chọn PDF: các bước ẩn hoặc mờ | Dòng đỏ: PDF hỏng, có mật khẩu hoặc là ảnh quét | Không áp dụng (một vai trò) |
| MH-003 Slide | Bảng kiểm tra tuân thủ và danh sách tiêu đề slide | Nút khóa, dòng đang xử lý | Chưa chọn file: chưa có bảng | Dòng đỏ: file .ppt cũ, hỏng hoặc không có slide | Không áp dụng (một vai trò) |
| MH-004 Xử lý hàng loạt | Bảng từng file với trạng thái ok, cần rà soát, lỗi | Thanh tiến độ | Chưa chọn file: nút Bắt đầu không dùng được | Dòng lỗi theo từng file, lô vẫn tiếp tục | Không áp dụng (một vai trò) |

## 4. UI – Giao diện

### 4.1 Danh mục màn hình, đối chiếu code

| Mã | Tên | Chức năng | Vai trò | API gọi | File trong code | Ảnh |
| --- | --- | --- | --- | --- | --- | --- |
| MH-001 | Văn bản | Đọc file, điền form, chọn thể thức, tạo file Word | Người dùng | API-001; API-002; API-003; API-004; API-005; API-006; API-007; API-008; API-009 | `app/static/index.html` | MH-001_1280.png, MH-001_360.png, MH-001_768.png |
| MH-002 | PDF | Phân tích và xử lý PDF | Người dùng | API-003; API-004; API-005; API-010; API-011 | `app/static/index.html` | MH-002_1280.png, MH-002_360.png, MH-002_768.png |
| MH-003 | Slide | Phân tích và chuẩn hóa slide | Người dùng | API-003; API-004; API-005; API-012; API-013 | `app/static/index.html` | MH-003_1280.png, MH-003_360.png, MH-003_768.png |
| MH-004 | Xử lý hàng loạt | Xử lý lô file, tải ZIP | Người dùng | API-014; API-015; API-016 | `app/static/index.html` | MH-004_1280.png, MH-004_360.png, MH-004_768.png |

### 4.2 Quy chuẩn giao diện

| Mục | Nội dung |
| --- | --- |
| Bản mô phỏng | file trong ho-so/1-thiet-ke/mo-phong/ (ảnh chụp giao diện hiện trạng) |
| Màu chính | #1f5fbf trên nền trắng (tương phản trên 4,5:1); chế độ tối #5b9bff |
| Cỡ chữ | Thân 0,95 rem, tiêu đề 1,5 rem |
| Khoảng cách | 4 px làm đơn vị cơ bản |
| Thành phần dùng lại | Nút chính xanh, khung có tiêu đề (fieldset), ô chọn, danh sách cảnh báo vàng, dòng lỗi đỏ |
| Cỡ màn hình kiểm | 360, 768, 1280 px |

### 4.3 Đặc tả từng màn hình: thiết kế, bản mô phỏng, bản chạy thật

#### MH-001 Văn bản

Vai trò: Người dùng · Câu chuyện: CC-001; CC-002; CC-003; CC-004; CC-009 · Đường dẫn: `/`

| Mục | Thiết kế |
| --- | --- |
| Mục đích | Người dùng đưa văn bản về đúng thể thức và tải file Word chuẩn |
| Vào từ / đi tới | Mở trang chủ (tab mặc định); chuyển sang các tab khác bằng thanh tab |
| Bố cục | Tiêu đề trang, thanh bốn tab, rồi các khung xếp dọc: Bước 1 tải file, Thể thức áp dụng, Bước 2 thông tin văn bản, Nội dung, Chữ ký và nơi nhận, Chữ ký tay và con dấu, Phụ lục; chân trang chữ ký tác giả. Điện thoại: một cột |
| Hành vi | Bấm Đọc file: gọi API-006, điền form, hiện cảnh báo. Bấm Tạo file Word: gọi API-007 rồi tải file. Dò ký tự lạ: API-009. Rà soát: API-008 |
| Kiểm tra nhập | Server kiểm bằng schema; thiếu hoặc sai thì báo "Dữ liệu gửi lên không hợp lệ" (422) |
| Thông báo | Thành công: tải file về; cảnh báo: danh sách vàng phía trên form; lỗi: dòng đỏ có lý do |

| Trường hiển thị | Nút (quyền) | Lọc | Sắp xếp | Số dòng/trang |
| --- | --- | --- | --- | --- |
| Thể thức, mẫu chọn nhanh, thành phần thể thức, thông tin văn bản, nội dung, chữ ký, nơi nhận, phụ lục, cảnh báo | Đọc file và điền form, Dò ký tự lạ, Tạo file Word, Xóa form (Người dùng) | Không | Không | Không phân trang |

**Bản thiết kế (chụp từ mô phỏng đã duyệt ở C3):**

![MH-001_1280](anh-thiet-ke/MH-001_1280.png)

![MH-001_360](anh-thiet-ke/MH-001_360.png)

![MH-001_768](anh-thiet-ke/MH-001_768.png)

**Bản chạy thật:**

![MH-001_1280](anh-man-hinh/MH-001_1280.png)

![MH-001_360](anh-man-hinh/MH-001_360.png)

![MH-001_768](anh-man-hinh/MH-001_768.png)

#### MH-002 PDF

Vai trò: Người dùng · Câu chuyện: CC-005 · Đường dẫn: `/`

| Mục | Thiết kế |
| --- | --- |
| Mục đích | Gắn dấu trang, watermark, chữ ký, mộc, số trang vào PDF |
| Vào từ / đi tới | Bấm tab PDF; xong tải file PDF kết quả |
| Bố cục | Các khung Bước 1 đến Bước 5 xếp dọc |
| Hành vi | Chọn PDF gọi API-010 để phân tích; bấm xử lý gọi API-011 gửi gói VBN1 (JSON và các tệp ảnh) |
| Kiểm tra nhập | PDF phải mở được; ảnh PNG hoặc JPEG |
| Thông báo | Cảnh báo qua tiêu đề X-Canh-Bao; lỗi 400 kèm lý do |

| Trường hiển thị | Nút (quyền) | Lọc | Sắp xếp | Số dòng/trang |
| --- | --- | --- | --- | --- |
| Kết quả phân tích PDF, dấu trang gợi ý, watermark, chữ ký và mộc, số trang | Phân tích, Xử lý và tải (Người dùng) | Không | Không | Không phân trang |

**Bản thiết kế (chụp từ mô phỏng đã duyệt ở C3):**

![MH-002_1280](anh-thiet-ke/MH-002_1280.png)

![MH-002_360](anh-thiet-ke/MH-002_360.png)

![MH-002_768](anh-thiet-ke/MH-002_768.png)

**Bản chạy thật:**

![MH-002_1280](anh-man-hinh/MH-002_1280.png)

![MH-002_360](anh-man-hinh/MH-002_360.png)

![MH-002_768](anh-man-hinh/MH-002_768.png)

#### MH-003 Slide

Vai trò: Người dùng · Câu chuyện: CC-006; CC-007 · Đường dẫn: `/`

| Mục | Thiết kế |
| --- | --- |
| Mục đích | Chuyển PowerPoint thô thành slide chuẩn |
| Vào từ / đi tới | Bấm tab Slide; xong tải slide-chuan.pptx |
| Bố cục | Một khung chính: chọn file, kiểu slide, thông tin bài, bảng kiểm tra và tiêu đề |
| Hành vi | Phân tích gọi API-012; chuyển gọi API-013 |
| Kiểm tra nhập | Chỉ nhận .pptx; .ppt báo hướng dẫn lưu lại |
| Thông báo | Tóm tắt kiểm tra tuân thủ sau chuẩn hóa trong danh sách cảnh báo |

| Trường hiển thị | Nút (quyền) | Lọc | Sắp xếp | Số dòng/trang |
| --- | --- | --- | --- | --- |
| Kiểu slide, tên bài, giảng viên, đơn vị, kết quả kiểm tra, danh sách tiêu đề | Phân tích, Chuyển thành slide chuẩn (Người dùng) | Không | Theo thứ tự slide | Không phân trang |

**Bản thiết kế (chụp từ mô phỏng đã duyệt ở C3):**

![MH-003_1280](anh-thiet-ke/MH-003_1280.png)

![MH-003_360](anh-thiet-ke/MH-003_360.png)

![MH-003_768](anh-thiet-ke/MH-003_768.png)

**Bản chạy thật:**

![MH-003_1280](anh-man-hinh/MH-003_1280.png)

![MH-003_360](anh-man-hinh/MH-003_360.png)

![MH-003_768](anh-man-hinh/MH-003_768.png)

#### MH-004 Xử lý hàng loạt

Vai trò: Người dùng · Câu chuyện: CC-008 · Đường dẫn: `/`

| Mục | Thiết kế |
| --- | --- |
| Mục đích | Xử lý nhiều file một lần |
| Vào từ / đi tới | Bấm tab Xử lý hàng loạt; xong tải ZIP |
| Bố cục | Bốn khung: chọn việc, chọn file hoặc thư mục, tùy chọn, chạy kèm bảng kết quả |
| Hành vi | Tạo lô API-014; gửi từng file API-015; tải ZIP API-016 |
| Kiểm tra nhập | Lô hết hạn hoặc mã sai trả 404 hoặc 400 |
| Thông báo | Từng file một dòng ok, cần rà soát hoặc lỗi |

| Trường hiển thị | Nút (quyền) | Lọc | Sắp xếp | Số dòng/trang |
| --- | --- | --- | --- | --- |
| Việc cần làm, danh sách file, tùy chọn theo việc, tiến độ, bảng kết quả từng file | Bắt đầu xử lý, Tải tất cả (ZIP kèm BAO-CAO.csv) (Người dùng) | Không | Theo thứ tự xử lý | Không phân trang |

**Bản thiết kế (chụp từ mô phỏng đã duyệt ở C3):**

![MH-004_1280](anh-thiet-ke/MH-004_1280.png)

![MH-004_360](anh-thiet-ke/MH-004_360.png)

![MH-004_768](anh-thiet-ke/MH-004_768.png)

**Bản chạy thật:**

![MH-004_1280](anh-man-hinh/MH-004_1280.png)

![MH-004_360](anh-man-hinh/MH-004_360.png)

![MH-004_768](anh-man-hinh/MH-004_768.png)


## 5. HLD – Kiến trúc tổng thể

```mermaid
flowchart LR
  ND[Người dùng] --> FE[Giao diện app/static]
  FE -->|fetch /api| BR{Cầu nối bridge.js}
  BR -->|máy chủ có sẵn| BE[FastAPI app/main.py]
  BR -->|bản web| PY[Pyodide worker]
  BE --> CORE[api_core.xu_ly]
  PY --> CORE
  CORE --> FS[(Thư mục tạm của lô)]
```

| Mã | Lớp | Tên | Công nghệ | Vai trò | Thư mục code | Trong code |
| --- | --- | --- | --- | --- | --- | --- |
| TP-01 | Front-end | Giao diện một trang | HTML, JavaScript thuần, pdf.js | Bốn tab, gọi API, vẽ trang PDF thành ảnh | `app/static` | Có (6 file) |
| TP-02 | Back-end | Máy chủ API | Python 3.10+, FastAPI, uvicorn | Nhận yêu cầu và gọi lớp xử lý chung | `app` | Có (76 file) |
| TP-03 | Back-end | Lõi xử lý | python-docx 1.2, python-pptx 1.0, pypdf, Pillow, PyYAML | Đọc, nhận diện, dựng Word, slide, PDF | `app` | Có (76 file) |
| TP-04 | Hạ tầng | Bộ chạy cục bộ và đóng gói | chay_app.py, tkinter, PyInstaller | Tìm cổng trống, mở trình duyệt, đóng .exe | `chay_app.py` | Có (1 file) |
| TP-05 | Hạ tầng | Bản web tĩnh | Pyodide 0.27.7, GitHub Pages | Chạy lõi Python trong trình duyệt | `scripts` | Có (2 file) |
| TP-06 | Hạ tầng | Công cụ dựng .exe | PyInstaller | Chỉ dùng khi dựng .exe trên Windows, không thuộc thư viện chạy | `cong-cu-build` | Có (1 file) |

### 5.1 Tích hợp với dịch vụ ngoài

| Mã | Dịch vụ | Dùng để | Địa chỉ | Khi lỗi | Bí mật lưu ở | Đối chiếu |
| --- | --- | --- | --- | --- | --- | --- |
| TH-01 | jsDelivr CDN | Tải bộ chạy Pyodide (chỉ bản web) | cdn.jsdelivr.net | Không thử lại; giao diện báo không khởi động được bản web, bản máy cá nhân không bị ảnh hưởng | Không có | Có trong code (app/static/pyodide_worker.js:4) |

### 5.2 Quyết định kiến trúc

| Mã | Quyết định | Phương án đã cân nhắc | Lý do | Hệ quả |
| --- | --- | --- | --- | --- |
| QDKT-001 | Chạy cục bộ trên 127.0.0.1, không CSDL, không tài khoản | Máy chủ chung có đăng nhập | Văn bản nội bộ không được rời máy; suy ra từ code | Không cần xác thực; không dùng được nhiều người trên một máy chủ chung |
| QDKT-002 | Một lớp xử lý api_core dùng chung cho FastAPI và Pyodide | Viết hai bản | Một mã nguồn chạy được cả hai nơi; suy ra từ code | Lõi không được phụ thuộc FastAPI |
| QDKT-003 | Cấu hình thể thức bằng YAML kế thừa | Gắn cứng trong code | Thêm thể thức không cần sửa code; suy ra từ code | Cần kiểm tra giá trị khi nạp |
| QDKT-004 | Gói VBN1 (JSON và tệp nhị phân) thay cho base64 | multipart, base64 | Tiết kiệm bộ nhớ, dùng chung hai chế độ; suy ra từ code | Định dạng riêng, cần test |
| QDKT-005 | Lô lưu trong thư mục tạm của hệ điều hành, hết hạn 6 giờ | Lưu trong bộ nhớ | File lớn; suy ra từ code | Dữ liệu còn trên đĩa tới khi có lô mới dọn |
| QDKT-006 | Đóng gói .exe bằng PyInstaller hoặc chạy bằng .venv | Docker | Người dùng Windows không cài Python; suy ra từ code | .exe chưa ký số, có thể bị cảnh báo |
| QDKT-007 | PyInstaller chỉ là công cụ dựng .exe, đặt trong source/cong-cu-build, không nằm trong danh sách thư viện chạy | Bỏ .exe, chỉ phát hành gói venv | PyInstaller theo GPLv2 kèm ngoại lệ cho phép phân phối chương trình đã đóng gói theo giấy phép riêng; chủ dự án đồng ý ngày 02/12/2026 | Văn bản giấy phép PyInstaller phải đi kèm khi phân phối .exe (THIRD-PARTY-LICENSES.md) |

### 5.3 Tính năng theo lớp

| Mã | Tính năng | Front-end (màn hình) | Back-end (API) | Dữ liệu | Giải thuật |
| --- | --- | --- | --- | --- | --- |
| CC-001 | Đọc file thô điền form | MH-001 Văn bản | API-006 * `` | Lô | GT-001 Nhận diện cấu trúc văn bản hành chính |
| CC-002 | Dựng Word đúng thể thức | MH-001 Văn bản | API-007 * `` | Profile | GT-002 Dựng văn bản Word theo profile |
| CC-003 | Rà soát form | MH-001 Văn bản | API-008 * `` | Profile | GT-003 Rà soát theo thể thức |
| CC-004 | Dò ký tự lạ | MH-001 Văn bản | API-009 * `` | – | GT-004 Dò và dọn ký tự lạ |
| CC-005 | Xử lý PDF | MH-002 PDF | API-010 * ``; API-011 * `` | – | GT-005 Xử lý PDF |
| CC-006 | Phân tích slide | MH-003 Slide | API-012 * `` | Profile | GT-006 Kiểm tuân thủ slide |
| CC-007 | Chuẩn hóa slide | MH-003 Slide | API-013 * `` | Profile | GT-007 Dựng lại slide |
| CC-008 | Xử lý hàng loạt | MH-004 Xử lý hàng loạt | API-014 * ``; API-015 * ``; API-016 * `` | Lô; Kết quả lô | GT-008 Xử lý lô an toàn |
| CC-009 | Chọn thể thức và tùy chỉnh | MH-001 Văn bản; MH-002 PDF; MH-003 Slide | API-003 * ``; API-004 * ``; API-005 * `` | Profile | GT-009 Nạp và kế thừa profile |
| CC-010 | Chạy cục bộ và web | MH-001 Văn bản | API-001 GET `/`; API-002 * `` | – | – |

## 6. Auth – Xác thực và phân quyền

_Không có sơ đồ xác thực._

### 6.1 Cơ chế xác thực và kiểm quyền

| Mục | Thiết kế | Kiểm bằng | Kết quả |
| --- | --- | --- | --- |
| Đăng nhập | Không áp dụng: không có tài khoản | Không áp dụng | – |
| Mật khẩu | Không áp dụng: không có tài khoản | Không áp dụng | – |
| Phiên | Không áp dụng: không có phiên | Không áp dụng | – |
| Kiểm quyền giao diện | Không áp dụng: một vai trò | Không áp dụng | – |
| Kiểm quyền API | Không áp dụng: một vai trò; chỉ nghe 127.0.0.1 khi chạy bằng chay_app.py | Kiểm tay: xem địa chỉ nghe | – |
| Kiểm quyền bản ghi | Mã lô 12 ký tự ngẫu nhiên là điều kiện duy nhất để lấy kết quả lô | KT-013 | KT-013 Đạt |

### 6.2 Ma trận phân quyền

| Vai trò | Dùng mọi chức năng |
| --- | --- |
| Người dùng | Có |

## 7. ERD – Dữ liệu

### 7.1 Thiết kế

_Chưa có bằng chứng._

| Bảng | Mục đích | Trường chính | Quan hệ | Đối chiếu |
| --- | --- | --- | --- | --- |
| Lô | Thư mục tạm chứa file vào và ra của một lần xử lý hàng loạt | mã lô, tệp | 1 lô có nhiều kết quả | Có trong code (File (thư mục tạm của hệ điều hành): app/lo.py:tao_lo) |
| Kết quả lô | Danh sách kết quả từng file của lô | goc, loai, trang_thai, ra, canh_bao | Thuộc một lô | Có trong code (File JSON (kq.json): app/lo.py:xu_ly_tep) |
| Profile | Cấu hình thể thức hoặc kiểu slide | name, loai, thanh_phan, page, margins_mm | Một profile có thể kế thừa profile khác (extends) | Có trong code (File YAML: app/profile.py:load_profile) |

### 7.2 Dữ liệu chi tiết, đối chiếu từng cột trong code

| Bảng | Trường | Kiểu | Bắt buộc | Ràng buộc | Nhạy cảm | Trong code |
| --- | --- | --- | --- | --- | --- | --- |
| Lô | ma_lo | chuỗi(12) | Có | PK, 12 ký tự thập lục phân ngẫu nhiên | Không | – |
| Lô | tep | thư mục | Có | File gốc và file kết quả của người dùng, tự xóa sau 6 giờ | Cá nhân | – |
| Kết quả lô | goc | chuỗi(120 mỗi cấp) | Có | Tên file gốc đã làm sạch | Cá nhân | – |
| Kết quả lô | loai | chuỗi | Có | Word, Slide hoặc PDF | Không | – |
| Kết quả lô | trang_thai | chuỗi | Có | ok, can_ra_soat, loi hoặc bo_qua | Không | – |
| Kết quả lô | ra | chuỗi | Không | Tên file kết quả | Cá nhân | – |
| Kết quả lô | canh_bao | danh sách chuỗi | Không | Cảnh báo kèm theo | Không | – |
| Profile | name | chuỗi | Có | Tên hiển thị | Không | – |
| Profile | loai | chuỗi | Có | van_ban hoặc slide | Không | – |
| Profile | thanh_phan | đối tượng | Không | Bật tắt từng thành phần | Không | – |

### 7.3 ERD sinh từ code

_Không tìm thấy bảng dữ liệu trong code (SQL, Prisma, Django, SQLAlchemy, TypeORM)._

## 8. API spec

Mọi API tìm thấy trong code (openapi, route khai báo, chú thích mã trên hàm xử lý), đối chiếu với thiết kế.

| Mã | Phương thức | Đường dẫn | Mục đích | MH dùng | Quyền | Đối chiếu |
| --- | --- | --- | --- | --- | --- | --- |
| API-001 | GET | `/` | Trang chủ kèm chân trang tác giả | MH-001 | Người dùng | Có trong code (app/api_core.py:393; app/main.py:46) |
| API-002 | GET | `/api/tac-gia` | Thông tin tác giả, dùng nhận biết chế độ máy chủ | MH-001 | Người dùng | Có trong code (app/api_core.py:393; app/main.py:46) |
| API-003 | GET | `/api/loai-van-ban` | Danh sách loại văn bản theo thể thức | MH-001 | Người dùng | Có trong code (app/api_core.py:396) |
| API-004 | GET | `/api/thong-tin` | Danh sách thể thức, kiểu slide, tùy chọn làm sạch | MH-001 | Người dùng | Có trong code (app/api_core.py:419) |
| API-005 | GET | `/api/profile/{id}` | Nội dung một profile | MH-001 | Người dùng | Có trong code (app/api_core.py:422) |
| API-006 | POST | `/api/import` | Đọc file Word, TXT, PDF thành các trường form | MH-001 | Người dùng | Có trong code (app/api_core.py:435) |
| API-007 | POST | `/api/cong-van/docx` | Dựng file Word chuẩn | MH-001 | Người dùng | Có trong code (app/api_core.py:436) |
| API-008 | POST | `/api/ra-soat` | Rà soát thông tin theo thể thức | MH-001 | Người dùng | Có trong code (app/api_core.py:437) |
| API-009 | POST | `/api/ky-tu-la` | Dò và dọn ký tự lạ | MH-001 | Người dùng | Có trong code (app/api_core.py:438) |
| API-010 | POST | `/api/pdf/phan-tich` | Phân tích PDF | MH-002 | Người dùng | Có trong code (app/api_core.py:439) |
| API-011 | POST | `/api/pdf/xu-ly` | Xử lý PDF | MH-002 | Người dùng | Có trong code (app/api_core.py:440) |
| API-012 | POST | `/api/slide/phan-tich` | Phân tích slide | MH-003 | Người dùng | Có trong code (app/api_core.py:441) |
| API-013 | POST | `/api/slide/chuan-hoa` | Dựng lại slide chuẩn | MH-003 | Người dùng | Có trong code (app/api_core.py:442) |
| API-014 | POST | `/api/lo/tao` | Tạo lô | MH-004 | Người dùng | Có trong code (app/api_core.py:446) |
| API-015 | POST | `/api/lo/{lo}/them` | Thêm và xử lý một file trong lô | MH-004 | Người dùng | Có trong code (app/api_core.py:449) |
| API-016 | GET | `/api/lo/{lo}/zip` | Tải ZIP kết quả của lô | MH-004 | Người dùng | Có trong code (app/api_core.py:426) |

### 8.1 Đầu vào, đầu ra, lỗi

| Mã | Đầu vào | Đầu ra | Lỗi trả về |
| --- | --- | --- | --- |
| API-001 | Không | 200: trang HTML | Không có |
| API-002 | Không | 200: chu_ky, ban_quyen | Không có |
| API-003 | the_thuc: chuỗi, không bắt buộc | 200: danh sách loại văn bản | 404: thể thức không tồn tại |
| API-004 | Không | 200: tac_gia, the_thuc, slide, mac_dinh_the_thuc, loai_van_ban, bi_danh_slide, tuy_chon_lam_sach | Không có |
| API-005 | id: chuỗi trong đường dẫn | 200: nội dung profile | 404: không có thể thức hoặc kiểu slide này |
| API-006 | ten: chuỗi có đuôi .docx, .txt hoặc .pdf; thân: nội dung file; lam_sach, tuy_chon_lam_sach không bắt buộc | 200: fields, canh_bao, hinh, ky_tu_la, da_don | 400: thân rỗng, file hỏng, sai đuôi, .doc cũ, PDF không có lớp chữ; 413: quá giới hạn |
| API-007 | profile: chuỗi trong query; thân: JSON theo schema CongVan | 200: file .docx, tiêu đề X-Canh-Bao | 400: profile không tồn tại; 422: dữ liệu không hợp lệ; 413 |
| API-008 | Thân JSON: fields, profile, thanh_phan, tuy_chinh | 200: ket_qua | 404: thể thức không tồn tại; 422: JSON không hợp lệ |
| API-009 | Thân JSON: text, che_do, lam_sach, tuy_chon | 200: phat_hien, tom_tat, cac_loai, van_ban_sach | 422: JSON không hợp lệ |
| API-010 | Thân: file PDF; profile, thanh_phan trong query | 200: kết quả phân tích | 400: thân rỗng hoặc PDF hỏng |
| API-011 | Thân: gói VBN1 gồm JSON tuy_chon, profile và tệp pdf cùng ảnh | 200: file PDF, X-Canh-Bao, X-Thong-Tin | 400: không phải gói VBN1, thiếu pdf, lỗi xử lý |
| API-012 | Thân: file .pptx hoặc gói VBN1; ten, kieu, tuy_chinh | 200: kết quả kiểm tra, tieu_de, canh_bao | 400: thiếu file, sai đuôi, file hỏng, không có slide |
| API-013 | Thân: file .pptx hoặc gói VBN1; ten, kieu, ten_bai, hoc_phan, giang_vien, don_vi, nam, tuy_chinh, tieu_de_moi | 200: file .pptx, X-Canh-Bao, X-So-Slide | 400: như API-012, JSON tham số sai |
| API-014 | Không | 200: lo (mã lô) | Không có |
| API-015 | lo: mã 12 ký tự trong đường dẫn; ten, che_do trong query; thân: file hoặc gói VBN1 | 200: kết quả một file | 400: thân rỗng, mã lô sai; 404: lô hết hạn |
| API-016 | lo: mã lô trong đường dẫn | 200: file ZIP | 404: không tìm thấy lô; 400: mã lô sai |

## 9. DFD – Luồng dữ liệu

```mermaid
flowchart LR
  U[Người dùng] -->|file Word, PDF, PPTX, tùy chọn| S(Chuẩn hóa văn bản và slide)
  S -->|file chuẩn, báo cáo, cảnh báo| U
```

```mermaid
flowchart LR
  U[Người dùng] -->|file thô| P1(Đọc và nhận diện)
  P1 -->|trường văn bản| P2(Rà soát)
  P2 -->|trường đã rà| P3(Dựng Word, PDF, slide)
  P3 -->|file chuẩn| U
  Y[(Profile YAML)] -->|thể thức| P3
  P3 -->|file kết quả của lô| D1[(Thư mục tạm của lô)]
  D1 -->|ZIP| U
```

## 10. LLD – Thiết kế chi tiết

| Module | Vị trí code | Lớp, hàm chính | Nhận gì, trả gì | Gọi tới | Dùng bảng | Đối chiếu |
| --- | --- | --- | --- | --- | --- | --- |
| Máy chủ | `app/main.py` | trang_chu, api | Yêu cầu HTTP → phản hồi | api_core | Không | Có trong code |
| Điều phối API | `app/api_core.py` | xu_ly, _dinh_tuyen | method, path, query, body → Resp | importers, renderers, lo, pdf_tools | Lô | Có trong code |
| Đọc Word | `app/importers/docx_reader.py` | doc_docx_ex, doc_txt | byte → danh sách Line | Không | Không | Có trong code |
| Nhận diện | `app/importers/phan_tich.py` | phan_tich | Line → trường | Không | Không | Có trong code |
| Dựng Word | `app/renderers/cong_van.py` | CongVanBuilder | CongVan → docx | profile, common, anh_ky | Profile | Có trong code |
| Slide | `app/renderers/slide_hoc_thuat.py` | dung_slide | SlideIn → pptx | slide_master, profile | Profile | Có trong code |
| PDF | `app/pdf_tools.py` | phan_tich, xu_ly_pdf | PDF → PDF | anh_ky, profile | Profile | Có trong code |
| Lô | `app/lo.py` | tao_lo, xu_ly_tep, tao_zip | file → kết quả, ZIP | các module trên | Lô, Kết quả lô | Có trong code |
| Khung gói | `app/khung.py` | dong_goi, tach | JSON và tệp ↔ byte | Không | Không | Có trong code |
| Khởi động | `chay_app.py` | main | Không → máy chủ và trình duyệt | app.main | Không | Có trong code |
| Giao diện | `app/static/index.html` | fetch cầu nối | Thao tác → gọi API | Pyodide worker | Không | Có trong code |

### 10.1 Sơ đồ trình tự theo luồng nghiệp vụ

**Trình tự WF-001**

```mermaid
sequenceDiagram
  actor ND as Người dùng
  ND->>FE: Chọn file, bấm Đọc file
  FE->>API: POST /api/import (API-006)
  API-->>FE: fields, canh_bao
  ND->>FE: Rà soát, bấm Tạo file Word
  FE->>API: POST /api/cong-van/docx (API-007)
  API-->>FE: file .docx
```

**Trình tự WF-002**

```mermaid
sequenceDiagram
  actor ND as Người dùng
  ND->>FE: Chọn PDF
  FE->>API: POST /api/pdf/phan-tich (API-010)
  API-->>FE: kết quả phân tích
  ND->>FE: Chọn tùy chọn, bấm xử lý
  FE->>API: POST /api/pdf/xu-ly (API-011)
  API-->>FE: file PDF
```

**Trình tự WF-003**

```mermaid
sequenceDiagram
  actor ND as Người dùng
  ND->>FE: Chọn file PowerPoint
  FE->>API: POST /api/slide/phan-tich (API-012)
  API-->>FE: kiểm tra tuân thủ
  ND->>FE: Điền thông tin, bấm Chuyển
  FE->>API: POST /api/slide/chuan-hoa (API-013)
  API-->>FE: file slide-chuan.pptx
```

**Trình tự WF-004**

```mermaid
sequenceDiagram
  actor ND as Người dùng
  ND->>FE: Chọn việc và file, bấm Bắt đầu
  FE->>API: POST /api/lo/tao (API-014)
  API-->>FE: mã lô
  loop từng file
    FE->>API: POST /api/lo/{lo}/them (API-015)
    API-->>FE: kết quả file
  end
  FE->>API: GET /api/lo/{lo}/zip (API-016)
  API-->>FE: ZIP
```


## 11. Logic nghiệp vụ

Mỗi dòng là một ca kiểm thử tự động: quy tắc và code không thể lệch nhau.

| Ca | Quy tắc | Đầu vào | Kết quả đúng | Kết quả |
| --- | --- | --- | --- | --- |
| KT-001 | QT-001: Ngày nhỏ hơn 10 và tháng 1, 2 ghi thêm số 0 phía trước nếu p… | Ngày 05/01/2024, profile NĐ 30 | "ngày 05 tháng 01 năm 2024" | Đạt |
| KT-001 | QT-001 | Ngày 05/03/2024, profile NĐ 30 | "ngày 05 tháng 3 năm 2024" (tháng 3 không thêm số 0) | Đạt |
| KT-002 | QT-002: Số nhỏ hơn 10 ghi hai chữ số (05); ký hiệu viết hoa; số trốn… | Số 5, ký hiệu "snv-vp" | "Số: 05/SNV-VP" | Đạt |
| KT-004 | QT-003: Dòng đầu văn bản được coi là cơ quan chủ quản, các dòng sau … | File Word có dòng đầu "UBND TỈNH ABC", dòng hai "SỞ NỘI VỤ" | co_quan_chu_quan = UBND TỈNH ABC, co_quan_ban_hanh = SỞ NỘI VỤ, kèm cảnh báo "Đã đoán dòng đầu là cơ quan chủ quản" | Đạt |
| KT-005 | QT-004: Mọi từ trong file Word gốc phải còn trong kết quả nhập; thiế… | File Word có dòng "V/v đề nghị báo cáo số liệu" | Không có cảnh báo mất chữ (phần "V/v" do hệ thống tự in lại) | Đạt |
| KT-015 | QT-005: Lô xử lý lưu ở thư mục tạm của hệ điều hành, tự xóa sau 6 gi… | Thư mục lô có thời điểm sửa cuối cách đây 7 giờ, rồi tạo một lô mới | Thư mục lô cũ bị xóa | Đạt |
| KT-012 | QT-006: Mỗi file trong lô xử lý độc lập; file khác loại với việc đã … | Lô chế độ Word nhận file b.pptx | Trạng thái bo_qua, cảnh báo "Bỏ qua: lô này đang ở chế độ Word" | Đạt |
| KT-003 | QT-007: Giới hạn mỗi lần gửi mặc định 500 MB, đổi bằng VANBAN_MAX_MB | Giới hạn 10 byte, gửi 50 byte | Mã 413 | Đạt |
| KT-013 | QT-008: Tên file trong lô được làm sạch: bỏ "..", ổ đĩa, ký tự cấm, … | Tên file "../../etc/x.docx"; gửi hai lần a.docx | Tên ra "etc/x-chuan.docx"; "a-chuan.docx" rồi "a-chuan (2).docx" | Đạt |
| KT-011 | QT-009: Slide mỗi trang tối đa 5 khối ý; trang dài tách thành "(tiếp… | Slide có 12 ý | Hai slide nội dung: "Dài" và "Dài (tiếp)", kèm slide mở đầu và slide cảm ơn | Đạt |

## 12. Giải thuật

### GT-001 Nhận diện cấu trúc văn bản hành chính

- **Mục đích:** Biến danh sách dòng thô thành các trường (cơ quan, số, ngày, trích yếu, kính gửi, nội dung, chữ ký, nơi nhận); CC-001, QT-003, QT-004
- **Đầu vào:** Danh sách Line đọc từ Word, TXT hoặc PDF
- **Đầu ra:** Từ điển trường và danh sách cảnh báo
- **Các bước:**
    1. Dò khối đầu (cơ quan, số ký hiệu, địa danh ngày)
    2. Dò loại văn bản và trích yếu
    3. Dò kính gửi, các mục và điều
    4. Dò khối chữ ký và nơi nhận
    5. Phần còn lại là nội dung; phụ lục sau chữ ký giữ nguyên
    6. Đối chiếu mọi từ gốc với kết quả
- **Trường hợp biên:** Đầu văn bản dựng bằng bảng hoặc phím Tab; không có chữ ký; văn bản rỗng
- **Độ phức tạp:** Tuyến tính theo số dòng; chạy theo luồng phụ nên không chặn máy chủ
- **Vị trí code:** `app/importers/phan_tich.py:phan_tich` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-004 Đạt, KT-005 Đạt

### GT-002 Dựng văn bản Word theo profile

- **Mục đích:** Tạo file Word đúng thể thức; CC-002, QT-001, QT-002
- **Đầu vào:** Đối tượng CongVan và mã profile
- **Đầu ra:** Byte file .docx và danh sách cảnh báo
- **Các bước:**
    1. Nạp profile và áp tùy chỉnh
    2. Dựng đầu văn bản bằng bảng hai cột
    3. Dựng tên loại, trích yếu, kính gửi
    4. Phân tích nội dung thành mục, điều, bảng, hình
    5. Dựng khối chữ ký, nơi nhận, số trang, phụ lục
- **Trường hợp biên:** Thành phần bị tắt; không có ảnh chữ ký; phụ lục khổ ngang; bảng dài
- **Độ phức tạp:** Tuyến tính theo độ dài nội dung
- **Vị trí code:** `app/renderers/cong_van.py:CongVanBuilder` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-006 Đạt

### GT-003 Rà soát theo thể thức

- **Mục đích:** Báo thành phần thiếu hoặc sai theo profile; CC-003
- **Đầu vào:** Các trường form, mã profile, thành phần bật
- **Đầu ra:** Danh sách phát hiện
- **Các bước:**
    1. Nạp profile
    2. Với mỗi thành phần bật kiểm trường tương ứng
    3. Gom phát hiện theo mức
- **Trường hợp biên:** Profile không tồn tại (404)
- **Độ phức tạp:** Hằng số theo số trường
- **Vị trí code:** `app/ra_soat.py:ra_soat` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-007 Đạt

### GT-004 Dò và dọn ký tự lạ

- **Mục đích:** Tìm ký tự điều khiển, khoảng trắng và dấu lạ do sao chép; CC-004
- **Đầu vào:** Văn bản, chế độ gốc hoặc form, tùy chọn dọn
- **Đầu ra:** Danh sách phát hiện, văn bản sạch, số chỗ đã sửa theo loại
- **Các bước:**
    1. Quét từng ký tự theo bảng loại
    2. Gom theo loại
    3. Nếu dọn: áp từng tùy chọn
    4. Thống kê
- **Trường hợp biên:** Chuỗi rỗng; ký hiệu markdown ở chế độ form là hợp lệ; tối đa 300 phát hiện
- **Độ phức tạp:** Tuyến tính
- **Vị trí code:** `app/ky_tu_la.py:quet` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-008 Đạt

### GT-005 Xử lý PDF

- **Mục đích:** Gắn dấu trang, watermark, chữ ký, mộc, số trang; CC-005
- **Đầu vào:** Byte PDF, tùy chọn, tệp ảnh
- **Đầu ra:** Byte PDF và thông tin
- **Các bước:**
    1. Mở PDF
    2. Gợi ý dấu trang từ chữ trang
    3. Dựng lớp watermark và ảnh ký
    4. Chọn trang áp dụng
    5. Ghép lớp, đánh số trang
    6. Ghi PDF
- **Trường hợp biên:** PDF có mật khẩu, PDF ảnh, chọn trang ngoài phạm vi
- **Độ phức tạp:** Tuyến tính theo số trang; ảnh lớn tốn bộ nhớ
- **Vị trí code:** `app/pdf_tools.py:xu_ly_pdf` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-009 Đạt

### GT-006 Kiểm tuân thủ slide

- **Mục đích:** Chấm slide theo ngưỡng của profile; CC-006
- **Đầu vào:** Danh sách slide, profile
- **Đầu ra:** Phát hiện theo mức lỗi, cảnh báo, gợi ý, đạt
- **Các bước:**
    1. Kiểm màu, tính tỷ lệ tương phản
    2. Kiểm thông số
    3. Kiểm từng slide: số ý, độ dài, tiêu đề
- **Trường hợp biên:** Màu không hợp lệ thì bỏ qua cặp đó
- **Độ phức tạp:** Tuyến tính theo số slide
- **Vị trí code:** `app/slide_lint.py:phan_tich` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-010 Đạt

### GT-007 Dựng lại slide

- **Mục đích:** Tạo slide mới có mở đầu, mục lục, tách slide dài; CC-007, QT-009
- **Đầu vào:** Danh sách SlideIn, thông tin bài, profile
- **Đầu ra:** Byte .pptx, cảnh báo, số slide
- **Các bước:**
    1. Đọc slide thô
    2. Dựng master và layout
    3. Dựng slide mở đầu, mục lục
    4. Với mỗi slide tách khi quá 5 khối ý, đoạn dài tách theo câu
    5. Đánh số, chân trang, đưa Tài liệu tham khảo xuống cuối
- **Trường hợp biên:** Slide không có tiêu đề; đoạn dài không có dấu câu; hình, bảng, ghi chú diễn giả
- **Độ phức tạp:** Tuyến tính theo nội dung
- **Vị trí code:** `app/renderers/slide_hoc_thuat.py:dung_slide` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-011 Đạt

### GT-008 Xử lý lô an toàn

- **Mục đích:** Xử lý nhiều file độc lập và đóng gói; CC-008, QT-005, QT-006, QT-008
- **Đầu vào:** Mã lô, tên file, byte, tham số
- **Đầu ra:** Kết quả từng file và ZIP
- **Các bước:**
    1. Kiểm mã lô theo mẫu 12 ký tự thập lục phân
    2. Làm sạch đường dẫn tên file
    3. Bỏ qua file khác loại
    4. Chuyển đổi, bắt lỗi từng file
    5. Ghi kq.json, tạo ZIP với BAO-CAO.csv
- **Trường hợp biên:** Tên "../", trùng tên (thêm số thứ tự), lô hết hạn, file hỏng
- **Độ phức tạp:** Tuyến tính theo số file; ghi đĩa tạm
- **Vị trí code:** `app/lo.py:xu_ly_tep` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-012 Đạt, KT-013 Đạt

### GT-009 Nạp và kế thừa profile

- **Mục đích:** Hợp nhất profile con với profile cha và áp tùy chỉnh người dùng; CC-009
- **Đầu vào:** Mã profile, tùy chỉnh
- **Đầu ra:** Từ điển cấu hình
- **Các bước:**
    1. Đọc YAML
    2. Theo extends nạp cha, hợp nhất đệ quy
    3. Áp tùy chỉnh, kiểm giá trị
- **Trường hợp biên:** Profile không tồn tại; tùy chỉnh ngoài khoảng
- **Độ phức tạp:** Theo độ sâu kế thừa
- **Vị trí code:** `app/profile.py:load_profile` (đã đối chiếu, có trong code)
- **Kiểm thử:** KT-014 Đạt


## 13. Kiểm thử

### 13.1 Kế hoạch và kết quả đo theo từng mức

| Mức | Phạm vi | Công cụ | Tiêu chí đạt | Kết quả đo |
| --- | --- | --- | --- | --- |
| Đơn vị | QT, GT: nhận diện, định dạng ngày và số, làm sạch ký tự | pytest | 100% đạt, phủ từ 80% | 43/43 → Đạt; 80.2% → Đạt |
| Tích hợp | API đầu-cuối với file Word, PPTX, PDF thật, kiểm lỗi đầu vào, lô | pytest và TestClient | 100% đạt | 43/43 → Đạt |
| Giao diện | Mở bốn tab, thao tác Word, Slide, lô, không lỗi console | Playwright | Mọi MH mở được, không lỗi | chromium: không lỗi → Đạt |
| Hiệu năng | Thời gian xử lý file mẫu, file lớn | Đo bằng script | 95% dưới 5 giây với file mẫu | p95 33 ms, 0/300 lỗi → Đạt |
| Bảo mật | Quét thư viện, quét code, test đường dẫn | pip-audit, ruff | 0 lỗi mức cao | thư viện: Đạt; quét code: 0 lỗi mức cao/trung bình; test bảo mật: 3/3 đạt; 7 mục kiểm tay (Đăng nhập, Mật khẩu, Phiên, Kiểm quyền giao diện, Kiểm quyền API, Dữ liệu cá nhân, Nhật ký thao tác): đã qua UAT → Đạt; 0 → Đạt |
| Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài | Không áp dụng | Không áp dụng | Chưa có bằng chứng |
| UAT | Kịch bản Must: Word, PDF, Slide, lô | Phiếu UAT | 100% Must đạt, chấp nhận | Must 10/10, tổng 12/12; người thử: ciro; kết luận: Chấp nhận. → Đạt |

### 13.2 Truy vết việc cần làm → yêu cầu → câu chuyện → kết quả test

| JTBD | YC | Yêu cầu | Ưu tiên | Câu chuyện | Kết quả test |
| --- | --- | --- | --- | --- | --- |
| JB-001 | YC-001 | Đọc file Word, TXT hoặc PDF có chữ và tự điền các ô của form (cơ quan, số, ngày, trích yếu, kính gửi, nội dung, chữ ký, nơi nhận) | Must | CC-001 | CC-001: 3/3 Đạt (LOI-001, LOI-008 đã sửa) |
| JB-001; JB-002 | YC-002 | Dựng file Word đúng thể thức theo profile đã chọn | Must | CC-002 | CC-002: 3/3 Đạt (LOI-002 đã sửa) |
| JB-001 | YC-003 | Rà soát thông tin nhập theo thể thức và báo chỗ thiếu hoặc sai | Should | CC-003 | CC-003: 1/1 Đạt |
| JB-001 | YC-004 | Dò và dọn ký tự lạ do sao chép hoặc dán từ chat | Should | CC-004 | CC-004: 1/1 Đạt |
| JB-003 | YC-005 | Xử lý PDF: dấu trang, watermark chữ hoặc hình, chữ ký và mộc, số trang, lưu dạng ảnh | Must | CC-005 | CC-005: 2/2 Đạt |
| JB-004 | YC-006 | Phân tích và chuẩn hóa slide theo kiểu đã chọn, báo cáo tuân thủ sau khi chuẩn hóa | Must | CC-006; CC-007 | CC-006: 1/1 Đạt; CC-007: 1/1 Đạt |
| JB-005 | YC-007 | Xử lý hàng loạt, một file lỗi không dừng cả lô, trả ZIP kèm BAO-CAO.csv | Must | CC-008 | CC-008: 5/5 Đạt (LOI-003, LOI-005, LOI-006 đã sửa) |
| JB-001; JB-002; JB-004 | YC-008 | Chọn thể thức hoặc kiểu slide, bật tắt từng thành phần, tùy chỉnh trình bày | Must | CC-009 | CC-009: 2/2 Đạt (LOI-004, LOI-007 đã sửa) |
| JB-006 | YC-009 | Chạy cục bộ không cần mạng và chạy được trên trình duyệt không cài gì | Must | CC-010 | CC-010: 2/2 Đạt |

## 14. Bảo mật, vận hành, cấu hình

### 14.1 Bảo mật

| Mục | Thiết kế | Kiểm bằng | Kết quả |
| --- | --- | --- | --- |
| Lưu bí mật | Không có bí mật; không có khóa API trong code | Quét bí mật tự động ở Bước 5 | – |
| Dữ liệu cá nhân | Văn bản người dùng nằm tạm trong thư mục tạm tối đa 6 giờ; không gửi ra ngoài | Kiểm tay | – |
| Nhật ký thao tác | Không ghi nhật ký nội dung | Không áp dụng | – |
| Tấn công phổ biến | Không có SQL; giao diện dùng textContent cho nội dung người dùng; tên file được làm sạch; giới hạn dung lượng | KT-013, KT-003 | KT-013 Đạt, KT-003 Đạt |

### 14.2 Vận hành

| Mục | Thiết kế |
| --- | --- |
| Nơi chạy | Máy cá nhân Windows (CHAY.bat hoặc .exe); GitHub Pages cho bản web |
| Tên miền và HTTPS | Cục bộ: http://127.0.0.1; bản web: tên miền github.io có HTTPS |
| Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài |
| Khôi phục | Không áp dụng; cài lại từ gói |
| Giám sát và cảnh báo | Không có; lỗi hiện trên giao diện |
| Ghi log | Uvicorn ghi tắt khi chạy bằng chay_app.py; không ghi nội dung văn bản |
| Triển khai và lùi bản | Giải nén gói mới; giữ thư mục bản cũ để quay lại |
| Chi phí hằng tháng | 0 đồng (Render gói free nếu triển khai, GitHub Pages miễn phí) |

### 14.3 Cấu hình (biến môi trường), đối chiếu code

| Biến | Dùng để | Bí mật | Giá trị mẫu | Đối chiếu |
| --- | --- | --- | --- | --- |
| VANBAN_MAX_MB | Giới hạn dung lượng mỗi lần gửi (MB) | Không | 500 | Code đọc ở app/main.py:19 |

## 15. Chất lượng cuối

| Tiêu chí | Chỉ tiêu | Đo được | Kết quả |
| --- | --- | --- | --- |
| Kiểm thử tự động | 100% đạt | 43/43 | Đạt |
| Độ phủ code | Từ 80% | 80.2% | Đạt |
| Kiểm tra code | 0 lỗi | 0 lỗi | Đạt |
| Lỗ hổng thư viện | 0 mức cao | 0 | Đạt |
| Dọn code | 0 mục chặn, 0 bí mật | 0 chặn, 89 cảnh báo | Đạt |
| Hiệu năng (PC-HN) | 95% dưới 500 ms với 20 yêu cầu đồng thời (trang chính và danh sách thể thức) | p95 33 ms, 0/300 lỗi | Đạt |
| Bảo mật (PC-BM) | 0 lỗ hổng mức cao; dữ liệu người dùng không rời máy (kiểm ở UAT B1, B3); giới hạn 500 MB mỗi lần gửi, đổi bằng VANBAN_MAX_MB (test KT-003) | thư viện: Đạt; quét code: 0 lỗi mức cao/trung bình; test bảo mật: 3/3 đạt; 7 mục kiểm tay (Đăng nhập, Mật khẩu, Phiên, Kiểm quyền giao diện, Kiểm quyền API, Dữ liệu cá nhân, Nhật ký thao tác): đã qua UAT | Đạt |
| Sao lưu (PC-SL) | Không áp dụng | – | Không áp dụng |
| Trình duyệt (PC-TD) | Mọi màn hình mở được, không lỗi, trên Chrome; Edge bản mới dùng cùng nhân Chromium | chromium: không lỗi | Đạt |
| UAT | 100% kịch bản Must | Must 10/10, tổng 12/12; người thử: ciro; kết luận: Chấp nhận. | Đạt |
| Lỗi S1, S2 còn mở | 0 | 0 | Đạt |
| Tài liệu bàn giao | Mô tả sản phẩm, hướng dẫn sử dụng, hướng dẫn vận hành; không còn chỗ trống | 3/3 đủ | Đạt |
| Giấy phép | LICENSE đúng giấy phép đã chọn; không thư viện copyleft mạnh; mọi thư viện rõ giấy phép | LicenseRef-Proprietary, chủ bản quyền Thevancorp-1801808400; 9 thư viện, copyleft mạnh 0, copyleft yếu 0, chưa rõ 0 | Đạt |
| Cài đặt và cập nhật | Cài trên máy sạch qua lệnh kiểm; cập nhật, quay lại, gỡ được; thư viện của máy không đổi | cài trên máy sạch: đạt; gỡ sạch: đạt; thư viện của máy không đổi: đạt; bản đầu, chưa có bản cũ để thử cập nhật | Đạt |

- Thay đổi sau chốt đầu tiên: v1.0.0: Gói phát hành v1.0.0 là gói venv (cài được, đo được trên máy dựng); file .exe tùy chọn do chủ dự án dựng trên Windows vì máy dựng là Linux
- Lỗi còn mở: Không có
- Triển khai: Chưa triển khai
- Bằng chứng gốc do công cụ sinh, gắn commit `d4cab76`, trong gói bằng chứng ở trên.

## 16. Tiếp nhận và cải tạo

Nhận code tại commit `445b341` (02/12/2026, tác giả trước: Thevancorp-1801808400). Từ mốc đến v1.0.0: 29 commit, 152 file thay đổi, 5610 dòng thêm, 770 dòng xóa. Chi tiết từng commit: phụ lục kỹ thuật mục 6.

_Không thấy bằng chứng mốc trong ho-so/2-san-xuat/bang-chung/445b341/._

**Vấn đề phát hiện khi tiếp nhận và cách xử lý**

| Mã | Mức | Vấn đề | Cách xử lý | Trạng thái |
| --- | --- | --- | --- | --- |
| LOI-001 | S3 | Không có test nào khi tiếp nhận | Thêm tests/test_api.py (12 test) | Đã sửa |
| LOI-002 | S4 | Biến và import không dùng (8 chỗ) | Xóa; pytest vẫn đạt | Đã sửa |
| LOI-003 | S3 | Máy chủ nạp cả thân vào bộ nhớ rồi mới kiểm giới hạn 500 MB | Kiểm Content-Length trước; test KT-003 | Đã sửa |
| LOI-004 | S4 | Chưa khóa phiên bản thư viện | Thêm requirements.lock | Đã sửa |
| LOI-005 | S3 | render.yaml triển khai công khai không có đăng nhập, lô file nằm chung thư mục tạm | Bỏ render.yaml, README ghi chỉ chạy cục bộ (C0-03) | Đã sửa |
| LOI-006 | S4 | Thư mục lô chỉ được dọn khi có lô mới được tạo | Xóa mọi lô khi tắt ứng dụng; test KT-017 (C0-04) | Đã sửa |
| LOI-007 | S4 | README nhắc thư mục mau-tho và out không có trong gói | Sửa README | Đã sửa |
| LOI-008 | S3 | Mọi công văn có "V/v" đều hiện cảnh báo sai "có 2 từ không thấy trong kết quả (ví dụ: v)" | Thêm "v" vào các chữ hệ thống tự in lại; test KT-005 | Đã sửa |

Quy tắc dựng lại từ code: QT-001 (C0 02/12/2026); QT-002 (C0 02/12/2026 (app/renderers/cong_van.py:39)); QT-003 (C0 02/12/2026 (app/importers/phan_tich.py)); QT-004 (C0 02/12/2026 (app/importers/doi_chieu.py)); QT-005 (C0 02/12/2026 (app/lo.py:24)); QT-006 (C0 02/12/2026 (app/lo.py:204)); QT-007 (C0 02/12/2026 (app/main.py:17)); QT-008 (C0 02/12/2026 (app/lo.py:84)); QT-009 (C0 02/12/2026 (README và app/renderers/slide_hoc_thuat.py)).

## Ký nghiệm thu

| Vai trò | Họ tên | Chữ ký | Ngày |
| --- | --- | --- | --- |
| Chủ dự án | Thevancorp-1801808400 | | |
| Khách hàng | Không áp dụng | | |
