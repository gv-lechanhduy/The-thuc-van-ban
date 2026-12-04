# Chuẩn hóa văn bản NĐ 30 và slide (VBND30)


## Thông tin

| Mục | Nội dung |
| --- | --- |
| Mã dự án | VBND30 |
| Khách hàng | Sản phẩm riêng |
| Cỡ | Vừa |
| Hạn chót | Không có |
| Ngân sách | Không có |
| Ngôn ngữ chú thích code | Tiếng Việt |

## Ký hiệu

| Mục | Nội dung |
| --- | --- |
| Tác giả | Thevancorp-1801808400 |
| Email commit | ciro4c@gmail.com |
| Năm | 2026 |
| Ghi đầu file | Có |
| Chân trang | Không |
| Giấy phép | Độc quyền |
| Chủ bản quyền | Thevancorp-1801808400 |

## Bối cảnh

Văn thư và nhân viên văn phòng thường nhận hoặc soạn văn bản Word, PDF và slide PowerPoint "thô": sai thể thức Nghị định 30/2020/NĐ-CP (quốc hiệu, tiêu ngữ, số ký hiệu, lề, cỡ chữ, nơi nhận), slide dài chữ, thiếu mục lục và số trang. Chỉnh tay mỗi văn bản mất nhiều phút, dễ sót lỗi và khó đồng nhất giữa nhiều người soạn. Văn bản hành chính còn chứa thông tin nội bộ nên không muốn tải lên dịch vụ trực tuyến hay đưa cho công cụ bên ngoài. Số liệu đo thời gian chỉnh tay và số lỗi hiện nay chưa có (xem CH-02).

## Mục tiêu

| Mã | Chỉ số | Hiện tại | Cần đạt | Thời hạn | Ngưỡng dừng |
| --- | --- | --- | --- | --- | --- |
| MT-01 | Thời gian từ file thô đến văn bản đúng thể thức | Chưa đo (chỉnh tay) | Dưới 2 phút mỗi văn bản, gồm cả rà soát | Chưa đặt | Chưa đặt |
| MT-02 | Dữ liệu người dùng gửi ra ngoài máy | 0 byte | 0 byte (trừ lần đầu tải bộ chạy Python ở bản web) | Liên tục | Có dữ liệu rời máy thì dừng và xử lý ngay |

## Phạm vi

| Mã | Hạng mục | Bản đầu |
| --- | --- | --- |
| HM-01 | Chuẩn hóa văn bản Word, TXT, PDF có chữ theo thể thức (NĐ 30, doanh nghiệp, giáo dục, Đảng, Đoàn, Công đoàn, BQP) | Trong |
| HM-02 | Xử lý PDF: dấu trang, watermark, chữ ký, mộc, đánh số trang, lưu dạng ảnh | Trong |
| HM-03 | Chuẩn hóa slide PowerPoint theo các kiểu slide (chuẩn, học thuật, báo cáo, thuyết trình, bán hàng, action) | Trong |
| HM-04 | Xử lý hàng loạt nhiều file hoặc cả thư mục, xuất ZIP kèm báo cáo | Trong |
| HM-05 | Chạy trên máy cá nhân (Python hoặc .exe) và trên GitHub Pages bằng Pyodide | Trong |
| HM-06 | Tài khoản, đăng nhập, lưu lịch sử văn bản trên máy chủ | Ngoài (đợt sau) |
| HM-07 | Đọc file .doc, .ppt cũ và PDF dạng ảnh (OCR) | Ngoài (đợt sau) |

## Ràng buộc

- Văn bản hành chính theo Nghị định 30/2020/NĐ-CP, Phụ lục I; các thể thức khác theo văn bản ghi trong từng profile.
- Không dùng trí tuệ nhân tạo, không cần mạng sau khi cài (bản web cần mạng lần đầu để tải Pyodide từ cdn.jsdelivr.net).
- Chạy Windows là chính (CHAY.bat, BUILD_EXE.bat); Python 3.10 trở lên.
- Điều khoản bản quyền: bảo lưu mọi quyền, không sửa chữ ký tác giả (LICENSE.txt, app/ban_quyen.py).

## Giả định và câu hỏi mở

| Mã | Nội dung | Trạng thái |
| --- | --- | --- |
| GD-01 | Chỉ có một loại người dùng (người dùng cục bộ), không phân vai trò | Chờ xác nhận |
| GD-02 | Ứng dụng chỉ chạy trên máy cá nhân hoặc trình duyệt, không triển khai công khai kèm dữ liệu thật | Chờ xác nhận |
| GD-03 | Các ngưỡng, thông số trong profile yaml là đúng với văn bản gốc đã viện dẫn | Chờ xác nhận |
| CH-01 | Email dùng đứng tên commit là gì? | Đã trả lời: ciro4c@gmail.com |
| CH-02 | Số liệu thực tế về thời gian chỉnh tay và số văn bản mỗi tuần để đặt chỉ tiêu MT-01? | Mở |
| CH-03 | Profile Đảng (Hướng dẫn 05-HD/VPTW 2026), Đoàn, Công đoàn, BQP nạp từ bản tóm tắt, chưa đối chiếu bản gốc: ai đối chiếu và khi nào? | Mở: giao diện đã hiện cảnh báo, việc đối chiếu bản gốc còn lại |
| CH-04 | render.yaml triển khai ứng dụng công khai không có đăng nhập: có định dùng thật không, hay chỉ để thử? | Mở |

## Việc cần làm (JTBD)

| Mã | Ai | Khi (tình huống) | Tôi muốn (việc cần xong) | Để (kết quả mong muốn) | Hiện làm thế nào, vướng gì | Đo thành công |
| --- | --- | --- | --- | --- | --- | --- |
| JB-001 | Văn thư cơ quan | Nhận bản thảo Word từ phòng chuyên môn trước giờ ban hành | Đưa bản thảo về đúng thể thức văn bản hành chính | Ký ban hành ngay, không bị trả lại vì sai thể thức | Chỉnh tay từng mục trong Word, mất 10 đến 20 phút, hay sót lề và nơi nhận | Số lỗi thể thức còn lại: chưa đo → 0 lỗi cảnh báo đỏ |
| JB-002 | Nhân viên doanh nghiệp, nhà trường | Cần gửi văn bản nội bộ hoặc ra ngoài trông chuẩn mực | Soạn nhanh văn bản theo mẫu của tổ chức mình | Văn bản đồng nhất giữa nhiều người soạn | Mỗi người tự định dạng một kiểu | Dùng chung một profile cho cả đơn vị |
| JB-003 | Văn thư | Có file PDF cần ban hành hoặc lưu trữ | Gắn dấu trang, watermark, chữ ký, mộc, số trang vào PDF | PDF dùng được ngay, dễ tra cứu | Dùng phần mềm PDF riêng, nhiều bước, mất 15 phút | Một lần xử lý, dưới 2 phút |
| JB-004 | Giảng viên, người thuyết trình | Có file PowerPoint thô sát giờ trình bày | Biến nó thành slide gọn, đúng chuẩn học thuật | Người nghe đọc được, không tràn chữ | Cắt chữ, căn lề, đánh số tay từng slide | Số slide vi phạm chuẩn: chưa đo → 0 lỗi |
| JB-005 | Văn thư, trợ lý | Có hàng chục file cần xử lý cùng kiểu | Xử lý cả lô và nhận về một gói kèm báo cáo | Không phải làm từng file | Làm lần lượt từng file | Một lần chạy cho cả thư mục |
| JB-006 | Người dùng máy không cài được phần mềm | Dùng máy công cộng hoặc máy bị khóa quyền | Dùng được công cụ mà không cài gì | Vẫn chuẩn hóa được văn bản | Không có cách thay thế | Mở trang web là dùng được |

## Yêu cầu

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

## Luồng nghiệp vụ

WF-001 Chuẩn hóa một văn bản Word

```mermaid
flowchart LR
  A[Chọn file Word thô] --> B[Đọc file và điền form]
  B --> C{Có cảnh báo?}
  C -- Có --> D[Rà soát, sửa ô]
  C -- Không --> E[Tạo file Word]
  D --> E
  E --> F[Tải file chuẩn]
```

WF-002 Xử lý PDF

```mermaid
flowchart LR
  A[Chọn PDF] --> B[Phân tích]
  B --> C[Chọn dấu trang, watermark, ký, mộc, số trang]
  C --> D[Xử lý]
  D --> E[Tải PDF kết quả]
```

WF-003 Chuẩn hóa slide

```mermaid
flowchart LR
  A[Chọn file PowerPoint] --> B[Phân tích, xem kiểm tra tuân thủ]
  B --> C[Điền tên bài, giảng viên, đơn vị, kiểu slide]
  C --> D[Chuyển thành slide chuẩn]
  D --> E[Tải slide-chuan.pptx]
```

WF-004 Xử lý hàng loạt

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

## Quy tắc nghiệp vụ

| Mã | Quy tắc | YC | Nguồn |
| --- | --- | --- | --- |
| QT-001 | Ngày nhỏ hơn 10 và tháng 1, 2 ghi thêm số 0 phía trước nếu profile bật (pad_day_below_10, pad_month_1_2) | YC-002 | C0 02/12/2026 |
| QT-002 | Số nhỏ hơn 10 ghi hai chữ số (05); ký hiệu viết hoa; số trống thì chừa chỗ điền tay | YC-002 | C0 02/12/2026 (app/renderers/cong_van.py:39) |
| QT-003 | Dòng đầu văn bản được coi là cơ quan chủ quản, các dòng sau là cơ quan ban hành; hệ thống báo để người dùng kiểm | YC-001 | C0 02/12/2026 (app/importers/phan_tich.py) |
| QT-004 | Mọi từ trong file Word gốc phải còn trong kết quả nhập; thiếu thì cảnh báo | YC-001 | C0 02/12/2026 (app/importers/doi_chieu.py) |
| QT-005 | Lô xử lý lưu ở thư mục tạm của hệ điều hành, tự xóa sau 6 giờ (khi có lô mới được tạo) | YC-007 | C0 02/12/2026 (app/lo.py:24) |
| QT-006 | Mỗi file trong lô xử lý độc lập; file khác loại với việc đã chọn bị bỏ qua, không tính là lỗi | YC-007 | C0 02/12/2026 (app/lo.py:204) |
| QT-007 | Giới hạn mỗi lần gửi mặc định 500 MB, đổi bằng VANBAN_MAX_MB | YC-009 | C0 02/12/2026 (app/main.py:17) |
| QT-008 | Tên file trong lô được làm sạch: bỏ "..", ổ đĩa, ký tự cấm, tối đa 8 cấp và 120 ký tự mỗi cấp | YC-007 | C0 02/12/2026 (app/lo.py:84) |
| QT-009 | Slide mỗi trang tối đa 5 khối ý; trang dài tách thành "(tiếp)", đoạn quá dài tách theo câu | YC-006 | C0 02/12/2026 (README và app/renderers/slide_hoc_thuat.py) |

### Ví dụ QT-001

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-001 | Ngày 05/01/2024, profile NĐ 30 | "ngày 05 tháng 01 năm 2024" |
| KT-001 | Ngày 05/03/2024, profile NĐ 30 | "ngày 05 tháng 3 năm 2024" (tháng 3 không thêm số 0) |

### Ví dụ QT-002

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-002 | Số 5, ký hiệu "snv-vp" | "Số: 05/SNV-VP" |

### Ví dụ QT-003

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-004 | File Word có dòng đầu "UBND TỈNH ABC", dòng hai "SỞ NỘI VỤ" | co_quan_chu_quan = UBND TỈNH ABC, co_quan_ban_hanh = SỞ NỘI VỤ, kèm cảnh báo "Đã đoán dòng đầu là cơ quan chủ quản" |

### Ví dụ QT-004

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-005 | File Word có dòng "V/v đề nghị báo cáo số liệu" | Không có cảnh báo mất chữ (phần "V/v" do hệ thống tự in lại) |

### Ví dụ QT-005

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-015 | Thư mục lô có thời điểm sửa cuối cách đây 7 giờ, rồi tạo một lô mới | Thư mục lô cũ bị xóa |

### Ví dụ QT-006

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-012 | Lô chế độ Word nhận file b.pptx | Trạng thái bo_qua, cảnh báo "Bỏ qua: lô này đang ở chế độ Word" |

### Ví dụ QT-007

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-003 | Giới hạn 10 byte, gửi 50 byte | Mã 413 |

### Ví dụ QT-008

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-013 | Tên file "../../etc/x.docx"; gửi hai lần a.docx | Tên ra "etc/x-chuan.docx"; "a-chuan.docx" rồi "a-chuan (2).docx" |

### Ví dụ QT-009

| KT | Đầu vào | Kết quả đúng |
| --- | --- | --- |
| KT-011 | Slide có 12 ý | Hai slide nội dung: "Dài" và "Dài (tiếp)", kèm slide mở đầu và slide cảm ơn |

## Phân quyền

| Vai trò | Dùng mọi chức năng |
| --- | --- |
| Người dùng | Có |

## Yêu cầu phi chức năng

| Mã | Tiêu chí | Chỉ tiêu | Cách đo |
| --- | --- | --- | --- |
| PC-HN | Hiệu năng | 95% dưới 500 ms với 20 yêu cầu đồng thời (trang chính và danh sách thể thức) | do_bang_chung hieu-nang |
| PC-BM | Bảo mật | 0 lỗ hổng mức cao; dữ liệu người dùng không rời máy (kiểm ở UAT B1, B3); giới hạn 500 MB mỗi lần gửi, đổi bằng VANBAN_MAX_MB (test KT-003) | do_bang_chung bao-mat và phiếu UAT |
| PC-SL | Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài | Không áp dụng |
| PC-TD | Trình duyệt | Mọi màn hình mở được, không lỗi, trên Chrome; Edge bản mới dùng cùng nhân Chromium | do_bang_chung anh (Chromium) |

## Luồng người dùng

```mermaid
flowchart LR
  A[MH-001 Văn bản] -->|bấm tab PDF| B[MH-002 PDF]
  A -->|bấm tab Slide| C[MH-003 Slide]
  A -->|bấm tab Xử lý hàng loạt| D[MH-004 Xử lý hàng loạt]
  B -->|lỗi| B
  C -->|lỗi| C
  D -->|lỗi| D
```

## Màn hình

| Mã | Tên | CC | Vai trò dùng | Chức năng | Đường dẫn |
| --- | --- | --- | --- | --- | --- |
| MH-001 | Văn bản | CC-001; CC-002; CC-003; CC-004; CC-009 | Người dùng | Đọc file, điền form, chọn thể thức, tạo file Word | / |
| MH-002 | PDF | CC-005 | Người dùng | Phân tích và xử lý PDF | / |
| MH-003 | Slide | CC-006; CC-007 | Người dùng | Phân tích và chuẩn hóa slide | / |
| MH-004 | Xử lý hàng loạt | CC-008 | Người dùng | Xử lý lô file, tải ZIP | / |

Bản đồ màn hình (bốn tab trên một trang):

```mermaid
flowchart LR
  MH1[MH-001 Văn bản] --- MH2[MH-002 PDF]
  MH2 --- MH3[MH-003 Slide]
  MH3 --- MH4[MH-004 Xử lý hàng loạt]
```

## Giao diện từng màn hình

| MH | Trường hiển thị | Nút (quyền) | Lọc | Sắp xếp | Số dòng/trang |
| --- | --- | --- | --- | --- | --- |
| MH-001 | Thể thức, mẫu chọn nhanh, thành phần thể thức, thông tin văn bản, nội dung, chữ ký, nơi nhận, phụ lục, cảnh báo | Đọc file và điền form, Dò ký tự lạ, Tạo file Word, Xóa form (Người dùng) | Không | Không | Không phân trang |
| MH-002 | Kết quả phân tích PDF, dấu trang gợi ý, watermark, chữ ký và mộc, số trang | Phân tích, Xử lý và tải (Người dùng) | Không | Không | Không phân trang |
| MH-003 | Kiểu slide, tên bài, giảng viên, đơn vị, kết quả kiểm tra, danh sách tiêu đề | Phân tích, Chuyển thành slide chuẩn (Người dùng) | Không | Theo thứ tự slide | Không phân trang |
| MH-004 | Việc cần làm, danh sách file, tùy chọn theo việc, tiến độ, bảng kết quả từng file | Bắt đầu xử lý, Tải tất cả (ZIP kèm BAO-CAO.csv) (Người dùng) | Không | Theo thứ tự xử lý | Không phân trang |

## Trạng thái màn hình

| MH | Bình thường | Đang tải | Rỗng | Lỗi | Không có quyền |
| --- | --- | --- | --- | --- | --- |
| MH-001 | Form điền sẵn thông tin đọc được kèm cảnh báo màu vàng | Nút bị khóa, dòng "Đang xử lý..." | Form trống, gợi ý chọn file Word hoặc nhập tay | Dòng đỏ nêu lý do (file hỏng, sai đuôi) và cách sửa: lưu lại thành .docx | Không áp dụng (một vai trò) |
| MH-002 | Kết quả phân tích và các bước gắn dấu trang, watermark | Nút khóa, dòng "Đang xử lý..." | Chưa chọn PDF: các bước ẩn hoặc mờ | Dòng đỏ: PDF hỏng, có mật khẩu hoặc là ảnh quét | Không áp dụng (một vai trò) |
| MH-003 | Bảng kiểm tra tuân thủ và danh sách tiêu đề slide | Nút khóa, dòng đang xử lý | Chưa chọn file: chưa có bảng | Dòng đỏ: file .ppt cũ, hỏng hoặc không có slide | Không áp dụng (một vai trò) |
| MH-004 | Bảng từng file với trạng thái ok, cần rà soát, lỗi | Thanh tiến độ | Chưa chọn file: nút Bắt đầu không dùng được | Dòng lỗi theo từng file, lô vẫn tiếp tục | Không áp dụng (một vai trò) |

## Đặc tả màn hình

### MH-001 Văn bản

| Mục | Nội dung |
| --- | --- |
| Mục đích | Người dùng đưa văn bản về đúng thể thức và tải file Word chuẩn |
| Vào từ / đi tới | Mở trang chủ (tab mặc định); chuyển sang các tab khác bằng thanh tab |
| Bố cục | Tiêu đề trang, thanh bốn tab, rồi các khung xếp dọc: Bước 1 tải file, Thể thức áp dụng, Bước 2 thông tin văn bản, Nội dung, Chữ ký và nơi nhận, Chữ ký tay và con dấu, Phụ lục; chân trang chữ ký tác giả. Điện thoại: một cột |
| Hành vi | Bấm Đọc file: gọi API-006, điền form, hiện cảnh báo. Bấm Tạo file Word: gọi API-007 rồi tải file. Dò ký tự lạ: API-009. Rà soát: API-008 |
| Kiểm tra nhập | Server kiểm bằng schema; thiếu hoặc sai thì báo "Dữ liệu gửi lên không hợp lệ" (422) |
| Thông báo | Thành công: tải file về; cảnh báo: danh sách vàng phía trên form; lỗi: dòng đỏ có lý do |

### MH-002 PDF

| Mục | Nội dung |
| --- | --- |
| Mục đích | Gắn dấu trang, watermark, chữ ký, mộc, số trang vào PDF |
| Vào từ / đi tới | Bấm tab PDF; xong tải file PDF kết quả |
| Bố cục | Các khung Bước 1 đến Bước 5 xếp dọc |
| Hành vi | Chọn PDF gọi API-010 để phân tích; bấm xử lý gọi API-011 gửi gói VBN1 (JSON và các tệp ảnh) |
| Kiểm tra nhập | PDF phải mở được; ảnh PNG hoặc JPEG |
| Thông báo | Cảnh báo qua tiêu đề X-Canh-Bao; lỗi 400 kèm lý do |

### MH-003 Slide

| Mục | Nội dung |
| --- | --- |
| Mục đích | Chuyển PowerPoint thô thành slide chuẩn |
| Vào từ / đi tới | Bấm tab Slide; xong tải slide-chuan.pptx |
| Bố cục | Một khung chính: chọn file, kiểu slide, thông tin bài, bảng kiểm tra và tiêu đề |
| Hành vi | Phân tích gọi API-012; chuyển gọi API-013 |
| Kiểm tra nhập | Chỉ nhận .pptx; .ppt báo hướng dẫn lưu lại |
| Thông báo | Tóm tắt kiểm tra tuân thủ sau chuẩn hóa trong danh sách cảnh báo |

### MH-004 Xử lý hàng loạt

| Mục | Nội dung |
| --- | --- |
| Mục đích | Xử lý nhiều file một lần |
| Vào từ / đi tới | Bấm tab Xử lý hàng loạt; xong tải ZIP |
| Bố cục | Bốn khung: chọn việc, chọn file hoặc thư mục, tùy chọn, chạy kèm bảng kết quả |
| Hành vi | Tạo lô API-014; gửi từng file API-015; tải ZIP API-016 |
| Kiểm tra nhập | Lô hết hạn hoặc mã sai trả 404 hoặc 400 |
| Thông báo | Từng file một dòng ok, cần rà soát hoặc lỗi |

## Quy chuẩn giao diện

| Mục | Nội dung |
| --- | --- |
| Bản mô phỏng | file trong ho-so/1-thiet-ke/mo-phong/ (ảnh chụp giao diện hiện trạng) |
| Màu chính | #1f5fbf trên nền trắng (tương phản trên 4,5:1); chế độ tối #5b9bff |
| Cỡ chữ | Thân 0,95 rem, tiêu đề 1,5 rem |
| Khoảng cách | 4 px làm đơn vị cơ bản |
| Thành phần dùng lại | Nút chính xanh, khung có tiêu đề (fieldset), ô chọn, danh sách cảnh báo vàng, dòng lỗi đỏ |
| Cỡ màn hình kiểm | 360, 768, 1280 px |

## Thành phần

| Mã | Lớp | Tên | Công nghệ | Vai trò | Thư mục code |
| --- | --- | --- | --- | --- | --- |
| TP-01 | Front-end | Giao diện một trang | HTML, JavaScript thuần, pdf.js | Bốn tab, gọi API, vẽ trang PDF thành ảnh | app/static |
| TP-02 | Back-end | Máy chủ API | Python 3.10+, FastAPI, uvicorn | Nhận yêu cầu và gọi lớp xử lý chung | app |
| TP-03 | Back-end | Lõi xử lý | python-docx 1.2, python-pptx 1.0, pypdf, Pillow, PyYAML | Đọc, nhận diện, dựng Word, slide, PDF | app |
| TP-04 | Hạ tầng | Bộ chạy cục bộ và đóng gói | chay_app.py, tkinter, PyInstaller | Tìm cổng trống, mở trình duyệt, đóng .exe | chay_app.py |
| TP-05 | Hạ tầng | Bản web tĩnh | Pyodide 0.27.7, GitHub Pages | Chạy lõi Python trong trình duyệt | scripts |
| TP-06 | Hạ tầng | Công cụ dựng .exe | PyInstaller | Chỉ dùng khi dựng .exe trên Windows, không thuộc thư viện chạy | cong-cu-build |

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

## Tích hợp

| Mã | Dịch vụ | Dùng để | Địa chỉ | Khi lỗi | Bí mật lưu ở |
| --- | --- | --- | --- | --- | --- |
| TH-01 | jsDelivr CDN | Tải bộ chạy Pyodide (chỉ bản web) | cdn.jsdelivr.net | Không thử lại; giao diện báo không khởi động được bản web, bản máy cá nhân không bị ảnh hưởng | Không có |

## Dữ liệu

Ứng dụng không dùng CSDL. Dữ liệu gồm file tạm của lô và các file cấu hình yaml đi kèm.

| Bảng | Mục đích | Trường chính | Quan hệ | Lưu ở | Vị trí code |
| --- | --- | --- | --- | --- | --- |
| Lô | Thư mục tạm chứa file vào và ra của một lần xử lý hàng loạt | mã lô, tệp | 1 lô có nhiều kết quả | File (thư mục tạm của hệ điều hành) | app/lo.py:tao_lo |
| Kết quả lô | Danh sách kết quả từng file của lô | goc, loai, trang_thai, ra, canh_bao | Thuộc một lô | File JSON (kq.json) | app/lo.py:xu_ly_tep |
| Profile | Cấu hình thể thức hoặc kiểu slide | name, loai, thanh_phan, page, margins_mm | Một profile có thể kế thừa profile khác (extends) | File YAML | app/profile.py:load_profile |

## Dữ liệu chi tiết

| Bảng | Trường | Kiểu | Bắt buộc | Ràng buộc | Nhạy cảm |
| --- | --- | --- | --- | --- | --- |
| Lô | ma_lo | chuỗi(12) | Có | PK, 12 ký tự thập lục phân ngẫu nhiên | Không |
| Lô | tep | thư mục | Có | File gốc và file kết quả của người dùng, tự xóa sau 6 giờ | Cá nhân |
| Kết quả lô | goc | chuỗi(120 mỗi cấp) | Có | Tên file gốc đã làm sạch | Cá nhân |
| Kết quả lô | loai | chuỗi | Có | Word, Slide hoặc PDF | Không |
| Kết quả lô | trang_thai | chuỗi | Có | ok, can_ra_soat, loi hoặc bo_qua | Không |
| Kết quả lô | ra | chuỗi | Không | Tên file kết quả | Cá nhân |
| Kết quả lô | canh_bao | danh sách chuỗi | Không | Cảnh báo kèm theo | Không |
| Profile | name | chuỗi | Có | Tên hiển thị | Không |
| Profile | loai | chuỗi | Có | van_ban hoặc slide | Không |
| Profile | thanh_phan | đối tượng | Không | Bật tắt từng thành phần | Không |

## Luồng dữ liệu

Mức 0

```mermaid
flowchart LR
  U[Người dùng] -->|file Word, PDF, PPTX, tùy chọn| S(Chuẩn hóa văn bản và slide)
  S -->|file chuẩn, báo cáo, cảnh báo| U
```

Mức 1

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

## API

| Mã | Phương thức | Đường dẫn | Mục đích | MH dùng | Quyền |
| --- | --- | --- | --- | --- | --- |
| API-001 | GET | / | Trang chủ kèm chân trang tác giả | MH-001 | Người dùng |
| API-002 | GET | /api/tac-gia | Thông tin tác giả, dùng nhận biết chế độ máy chủ | MH-001 | Người dùng |
| API-003 | GET | /api/loai-van-ban | Danh sách loại văn bản theo thể thức | MH-001 | Người dùng |
| API-004 | GET | /api/thong-tin | Danh sách thể thức, kiểu slide, tùy chọn làm sạch | MH-001 | Người dùng |
| API-005 | GET | /api/profile/{id} | Nội dung một profile | MH-001 | Người dùng |
| API-006 | POST | /api/import | Đọc file Word, TXT, PDF thành các trường form | MH-001 | Người dùng |
| API-007 | POST | /api/cong-van/docx | Dựng file Word chuẩn | MH-001 | Người dùng |
| API-008 | POST | /api/ra-soat | Rà soát thông tin theo thể thức | MH-001 | Người dùng |
| API-009 | POST | /api/ky-tu-la | Dò và dọn ký tự lạ | MH-001 | Người dùng |
| API-010 | POST | /api/pdf/phan-tich | Phân tích PDF | MH-002 | Người dùng |
| API-011 | POST | /api/pdf/xu-ly | Xử lý PDF | MH-002 | Người dùng |
| API-012 | POST | /api/slide/phan-tich | Phân tích slide | MH-003 | Người dùng |
| API-013 | POST | /api/slide/chuan-hoa | Dựng lại slide chuẩn | MH-003 | Người dùng |
| API-014 | POST | /api/lo/tao | Tạo lô | MH-004 | Người dùng |
| API-015 | POST | /api/lo/{lo}/them | Thêm và xử lý một file trong lô | MH-004 | Người dùng |
| API-016 | GET | /api/lo/{lo}/zip | Tải ZIP kết quả của lô | MH-004 | Người dùng |

## API chi tiết

| Mã | Đầu vào | Đầu ra | Lỗi |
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

## Giải thuật

### GT-001 Nhận diện cấu trúc văn bản hành chính

| Mục | Nội dung |
| --- | --- |
| Mục đích | Biến danh sách dòng thô thành các trường (cơ quan, số, ngày, trích yếu, kính gửi, nội dung, chữ ký, nơi nhận); CC-001, QT-003, QT-004 |
| Đầu vào | Danh sách Line đọc từ Word, TXT hoặc PDF |
| Đầu ra | Từ điển trường và danh sách cảnh báo |
| Các bước | 1) Dò khối đầu (cơ quan, số ký hiệu, địa danh ngày) 2) Dò loại văn bản và trích yếu 3) Dò kính gửi, các mục và điều 4) Dò khối chữ ký và nơi nhận 5) Phần còn lại là nội dung; phụ lục sau chữ ký giữ nguyên 6) Đối chiếu mọi từ gốc với kết quả |
| Trường hợp biên | Đầu văn bản dựng bằng bảng hoặc phím Tab; không có chữ ký; văn bản rỗng |
| Độ phức tạp | Tuyến tính theo số dòng; chạy theo luồng phụ nên không chặn máy chủ |
| Vị trí code | app/importers/phan_tich.py:phan_tich |
| Ca kiểm thử | KT-004, KT-005 |

### GT-002 Dựng văn bản Word theo profile

| Mục | Nội dung |
| --- | --- |
| Mục đích | Tạo file Word đúng thể thức; CC-002, QT-001, QT-002 |
| Đầu vào | Đối tượng CongVan và mã profile |
| Đầu ra | Byte file .docx và danh sách cảnh báo |
| Các bước | 1) Nạp profile và áp tùy chỉnh 2) Dựng đầu văn bản bằng bảng hai cột 3) Dựng tên loại, trích yếu, kính gửi 4) Phân tích nội dung thành mục, điều, bảng, hình 5) Dựng khối chữ ký, nơi nhận, số trang, phụ lục |
| Trường hợp biên | Thành phần bị tắt; không có ảnh chữ ký; phụ lục khổ ngang; bảng dài |
| Độ phức tạp | Tuyến tính theo độ dài nội dung |
| Vị trí code | app/renderers/cong_van.py:CongVanBuilder |
| Ca kiểm thử | KT-006 |

### GT-003 Rà soát theo thể thức

| Mục | Nội dung |
| --- | --- |
| Mục đích | Báo thành phần thiếu hoặc sai theo profile; CC-003 |
| Đầu vào | Các trường form, mã profile, thành phần bật |
| Đầu ra | Danh sách phát hiện |
| Các bước | 1) Nạp profile 2) Với mỗi thành phần bật kiểm trường tương ứng 3) Gom phát hiện theo mức |
| Trường hợp biên | Profile không tồn tại (404) |
| Độ phức tạp | Hằng số theo số trường |
| Vị trí code | app/ra_soat.py:ra_soat |
| Ca kiểm thử | KT-007 |

### GT-004 Dò và dọn ký tự lạ

| Mục | Nội dung |
| --- | --- |
| Mục đích | Tìm ký tự điều khiển, khoảng trắng và dấu lạ do sao chép; CC-004 |
| Đầu vào | Văn bản, chế độ gốc hoặc form, tùy chọn dọn |
| Đầu ra | Danh sách phát hiện, văn bản sạch, số chỗ đã sửa theo loại |
| Các bước | 1) Quét từng ký tự theo bảng loại 2) Gom theo loại 3) Nếu dọn: áp từng tùy chọn 4) Thống kê |
| Trường hợp biên | Chuỗi rỗng; ký hiệu markdown ở chế độ form là hợp lệ; tối đa 300 phát hiện |
| Độ phức tạp | Tuyến tính |
| Vị trí code | app/ky_tu_la.py:quet |
| Ca kiểm thử | KT-008 |

### GT-005 Xử lý PDF

| Mục | Nội dung |
| --- | --- |
| Mục đích | Gắn dấu trang, watermark, chữ ký, mộc, số trang; CC-005 |
| Đầu vào | Byte PDF, tùy chọn, tệp ảnh |
| Đầu ra | Byte PDF và thông tin |
| Các bước | 1) Mở PDF 2) Gợi ý dấu trang từ chữ trang 3) Dựng lớp watermark và ảnh ký 4) Chọn trang áp dụng 5) Ghép lớp, đánh số trang 6) Ghi PDF |
| Trường hợp biên | PDF có mật khẩu, PDF ảnh, chọn trang ngoài phạm vi |
| Độ phức tạp | Tuyến tính theo số trang; ảnh lớn tốn bộ nhớ |
| Vị trí code | app/pdf_tools.py:xu_ly_pdf |
| Ca kiểm thử | KT-009 |

### GT-006 Kiểm tuân thủ slide

| Mục | Nội dung |
| --- | --- |
| Mục đích | Chấm slide theo ngưỡng của profile; CC-006 |
| Đầu vào | Danh sách slide, profile |
| Đầu ra | Phát hiện theo mức lỗi, cảnh báo, gợi ý, đạt |
| Các bước | 1) Kiểm màu, tính tỷ lệ tương phản 2) Kiểm thông số 3) Kiểm từng slide: số ý, độ dài, tiêu đề |
| Trường hợp biên | Màu không hợp lệ thì bỏ qua cặp đó |
| Độ phức tạp | Tuyến tính theo số slide |
| Vị trí code | app/slide_lint.py:phan_tich |
| Ca kiểm thử | KT-010 |

### GT-007 Dựng lại slide

| Mục | Nội dung |
| --- | --- |
| Mục đích | Tạo slide mới có mở đầu, mục lục, tách slide dài; CC-007, QT-009 |
| Đầu vào | Danh sách SlideIn, thông tin bài, profile |
| Đầu ra | Byte .pptx, cảnh báo, số slide |
| Các bước | 1) Đọc slide thô 2) Dựng master và layout 3) Dựng slide mở đầu, mục lục 4) Với mỗi slide tách khi quá 5 khối ý, đoạn dài tách theo câu 5) Đánh số, chân trang, đưa Tài liệu tham khảo xuống cuối |
| Trường hợp biên | Slide không có tiêu đề; đoạn dài không có dấu câu; hình, bảng, ghi chú diễn giả |
| Độ phức tạp | Tuyến tính theo nội dung |
| Vị trí code | app/renderers/slide_hoc_thuat.py:dung_slide |
| Ca kiểm thử | KT-011 |

### GT-008 Xử lý lô an toàn

| Mục | Nội dung |
| --- | --- |
| Mục đích | Xử lý nhiều file độc lập và đóng gói; CC-008, QT-005, QT-006, QT-008 |
| Đầu vào | Mã lô, tên file, byte, tham số |
| Đầu ra | Kết quả từng file và ZIP |
| Các bước | 1) Kiểm mã lô theo mẫu 12 ký tự thập lục phân 2) Làm sạch đường dẫn tên file 3) Bỏ qua file khác loại 4) Chuyển đổi, bắt lỗi từng file 5) Ghi kq.json, tạo ZIP với BAO-CAO.csv |
| Trường hợp biên | Tên "../", trùng tên (thêm số thứ tự), lô hết hạn, file hỏng |
| Độ phức tạp | Tuyến tính theo số file; ghi đĩa tạm |
| Vị trí code | app/lo.py:xu_ly_tep |
| Ca kiểm thử | KT-012, KT-013 |

### GT-009 Nạp và kế thừa profile

| Mục | Nội dung |
| --- | --- |
| Mục đích | Hợp nhất profile con với profile cha và áp tùy chỉnh người dùng; CC-009 |
| Đầu vào | Mã profile, tùy chỉnh |
| Đầu ra | Từ điển cấu hình |
| Các bước | 1) Đọc YAML 2) Theo extends nạp cha, hợp nhất đệ quy 3) Áp tùy chỉnh, kiểm giá trị |
| Trường hợp biên | Profile không tồn tại; tùy chỉnh ngoài khoảng |
| Độ phức tạp | Theo độ sâu kế thừa |
| Vị trí code | app/profile.py:load_profile |
| Ca kiểm thử | KT-014 |

## Thiết kế chi tiết

| Module | Vị trí code | Lớp, hàm chính | Nhận gì, trả gì | Gọi tới | Dùng bảng |
| --- | --- | --- | --- | --- | --- |
| Máy chủ | app/main.py | trang_chu, api | Yêu cầu HTTP → phản hồi | api_core | Không |
| Điều phối API | app/api_core.py | xu_ly, _dinh_tuyen | method, path, query, body → Resp | importers, renderers, lo, pdf_tools | Lô |
| Đọc Word | app/importers/docx_reader.py | doc_docx_ex, doc_txt | byte → danh sách Line | Không | Không |
| Nhận diện | app/importers/phan_tich.py | phan_tich | Line → trường | Không | Không |
| Dựng Word | app/renderers/cong_van.py | CongVanBuilder | CongVan → docx | profile, common, anh_ky | Profile |
| Slide | app/renderers/slide_hoc_thuat.py | dung_slide | SlideIn → pptx | slide_master, profile | Profile |
| PDF | app/pdf_tools.py | phan_tich, xu_ly_pdf | PDF → PDF | anh_ky, profile | Profile |
| Lô | app/lo.py | tao_lo, xu_ly_tep, tao_zip | file → kết quả, ZIP | các module trên | Lô, Kết quả lô |
| Khung gói | app/khung.py | dong_goi, tach | JSON và tệp ↔ byte | Không | Không |
| Khởi động | chay_app.py | main | Không → máy chủ và trình duyệt | app.main | Không |
| Giao diện | app/static/index.html | fetch cầu nối | Thao tác → gọi API | Pyodide worker | Không |

### Trình tự WF-001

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

### Trình tự WF-002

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

### Trình tự WF-003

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

### Trình tự WF-004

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

## Quyết định kiến trúc

| Mã | Quyết định | Phương án đã cân nhắc | Lý do | Hệ quả |
| --- | --- | --- | --- | --- |
| QDKT-001 | Chạy cục bộ trên 127.0.0.1, không CSDL, không tài khoản | Máy chủ chung có đăng nhập | Văn bản nội bộ không được rời máy; suy ra từ code | Không cần xác thực; không dùng được nhiều người trên một máy chủ chung |
| QDKT-002 | Một lớp xử lý api_core dùng chung cho FastAPI và Pyodide | Viết hai bản | Một mã nguồn chạy được cả hai nơi; suy ra từ code | Lõi không được phụ thuộc FastAPI |
| QDKT-003 | Cấu hình thể thức bằng YAML kế thừa | Gắn cứng trong code | Thêm thể thức không cần sửa code; suy ra từ code | Cần kiểm tra giá trị khi nạp |
| QDKT-004 | Gói VBN1 (JSON và tệp nhị phân) thay cho base64 | multipart, base64 | Tiết kiệm bộ nhớ, dùng chung hai chế độ; suy ra từ code | Định dạng riêng, cần test |
| QDKT-005 | Lô lưu trong thư mục tạm của hệ điều hành, hết hạn 6 giờ | Lưu trong bộ nhớ | File lớn; suy ra từ code | Dữ liệu còn trên đĩa tới khi có lô mới dọn |
| QDKT-006 | Đóng gói .exe bằng PyInstaller hoặc chạy bằng .venv | Docker | Người dùng Windows không cài Python; suy ra từ code | .exe chưa ký số, có thể bị cảnh báo |
| QDKT-007 | PyInstaller chỉ là công cụ dựng .exe, đặt trong source/cong-cu-build, không nằm trong danh sách thư viện chạy | Bỏ .exe, chỉ phát hành gói venv | PyInstaller theo GPLv2 kèm ngoại lệ cho phép phân phối chương trình đã đóng gói theo giấy phép riêng; chủ dự án đồng ý ngày 02/12/2026 | Văn bản giấy phép PyInstaller phải đi kèm khi phân phối .exe (THIRD-PARTY-LICENSES.md) |

## Bảo mật

Xác thực: không áp dụng (ứng dụng cục bộ một người dùng, chỉ nghe ở 127.0.0.1).

| Mục | Thiết kế | Kiểm bằng |
| --- | --- | --- |
| Đăng nhập | Không áp dụng: không có tài khoản | Không áp dụng |
| Mật khẩu | Không áp dụng: không có tài khoản | Không áp dụng |
| Phiên | Không áp dụng: không có phiên | Không áp dụng |
| Kiểm quyền giao diện | Không áp dụng: một vai trò | Không áp dụng |
| Kiểm quyền API | Không áp dụng: một vai trò; chỉ nghe 127.0.0.1 khi chạy bằng chay_app.py | Kiểm tay: xem địa chỉ nghe |
| Kiểm quyền bản ghi | Mã lô 12 ký tự ngẫu nhiên là điều kiện duy nhất để lấy kết quả lô | KT-013 |
| Lưu bí mật | Không có bí mật; không có khóa API trong code | Quét bí mật tự động ở Bước 5 |
| Dữ liệu cá nhân | Văn bản người dùng nằm tạm trong thư mục tạm tối đa 6 giờ; không gửi ra ngoài | Kiểm tay |
| Nhật ký thao tác | Không ghi nhật ký nội dung | Không áp dụng |
| Tấn công phổ biến | Không có SQL; giao diện dùng textContent cho nội dung người dùng; tên file được làm sạch; giới hạn dung lượng | KT-013, KT-003 |

## Vận hành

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

## Đóng gói và cập nhật

| Mục | Thiết kế |
| --- | --- |
| Loại ứng dụng | Ứng dụng Windows / Python trên máy người dùng |
| Cách đóng gói | venv |
| Runtime | Python 3.13 |
| File khóa thư viện | requirements.lock |
| Lệnh build | Không áp dụng cho gói venv; file .exe (tùy chọn) dựng trên máy Windows bằng BUILD_EXE.bat, công cụ ở source/cong-cu-build |
| Kết quả build | Không áp dụng cho gói venv; .exe tùy chọn nằm ở dist/VanBanND30 |
| Lệnh chạy | python chay_app.py |
| Lệnh kiểm sau cài | python -c "import app.main" |
| Cài khi không có mạng | Có: gói mang sẵn mọi thư viện đã khóa |
| Nguồn cập nhật | Không tự cập nhật |
| Quay lại bản cũ | Giữ một bản trước; bản mới không qua lệnh kiểm thì không được dùng |
| Gỡ cài đặt | Xóa thư mục cài; không để lại gì trong hệ thống |
| Di trú dữ liệu khi lên bản mới | Không cần |

## Cấu hình

| Biến | Dùng để | Bí mật | Giá trị mẫu |
| --- | --- | --- | --- |
| VANBAN_MAX_MB | Giới hạn dung lượng mỗi lần gửi (MB) | Không | 500 |

## Kế hoạch kiểm thử

| Mức | Phạm vi | Công cụ | Tiêu chí đạt |
| --- | --- | --- | --- |
| Đơn vị | QT, GT: nhận diện, định dạng ngày và số, làm sạch ký tự | pytest | 100% đạt, phủ từ 80% |
| Tích hợp | API đầu-cuối với file Word, PPTX, PDF thật, kiểm lỗi đầu vào, lô | pytest và TestClient | 100% đạt |
| Giao diện | Mở bốn tab, thao tác Word, Slide, lô, không lỗi console | Playwright | Mọi MH mở được, không lỗi |
| Hiệu năng | Thời gian xử lý file mẫu, file lớn | Đo bằng script | 95% dưới 5 giây với file mẫu |
| Bảo mật | Quét thư viện, quét code, test đường dẫn | pip-audit, ruff | 0 lỗi mức cao |
| Sao lưu | Không áp dụng: không lưu dữ liệu người dùng lâu dài | Không áp dụng | Không áp dụng |
| UAT | Kịch bản Must: Word, PDF, Slide, lô | Phiếu UAT | 100% Must đạt, chấp nhận |

## Môi trường

| Hạng mục | Cần | Trạng thái | Ghi chú |
| --- | --- | --- | --- |
| Kho code | Thư mục, Git cục bộ | Có | Chưa có kho từ xa |
| Môi trường thử | Máy cá nhân | Có | |
| Môi trường thật | Máy cá nhân hoặc GitHub Pages | Có | 0 đồng |

Lệnh chạy: test `pytest` · chạy cục bộ `python chay_app.py`.

## Lỗi

| Mã | Mức | Mô tả | CC | Phát hiện | Cách xử lý | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| LOI-001 | S3 | Không có test nào khi tiếp nhận | CC-001 | Tiếp nhận | Thêm tests/test_api.py (12 test) | Đã sửa |
| LOI-002 | S4 | Biến và import không dùng (8 chỗ) | CC-002 | Tiếp nhận | Xóa; pytest vẫn đạt | Đã sửa |
| LOI-003 | S3 | Máy chủ nạp cả thân vào bộ nhớ rồi mới kiểm giới hạn 500 MB | CC-008 | Tiếp nhận | Kiểm Content-Length trước; test KT-003 | Đã sửa |
| LOI-004 | S4 | Chưa khóa phiên bản thư viện | CC-009 | Tiếp nhận | Thêm requirements.lock | Đã sửa |
| LOI-005 | S3 | render.yaml triển khai công khai không có đăng nhập, lô file nằm chung thư mục tạm | CC-008 | Tiếp nhận | Bỏ render.yaml, README ghi chỉ chạy cục bộ (C0-03) | Đã sửa |
| LOI-006 | S4 | Thư mục lô chỉ được dọn khi có lô mới được tạo | CC-008 | Tiếp nhận | Xóa mọi lô khi tắt ứng dụng; test KT-017 (C0-04) | Đã sửa |
| LOI-007 | S4 | README nhắc thư mục mau-tho và out không có trong gói | CC-009 | Tiếp nhận | Sửa README | Đã sửa |
| LOI-008 | S3 | Mọi công văn có "V/v" đều hiện cảnh báo sai "có 2 từ không thấy trong kết quả (ví dụ: v)" | CC-001 | Tiếp nhận | Thêm "v" vào các chữ hệ thống tự in lại; test KT-005 | Đã sửa |

## Nhật ký

| Ngày | Loại | Nội dung | Mã liên quan |
| --- | --- | --- | --- |
| 02/12/2026 | PTD | Gói phát hành v1.0.0 là gói venv (cài được, đo được trên máy dựng); file .exe tùy chọn do chủ dự án dựng trên Windows vì máy dựng là Linux | v1.0.0 |
| 02/12/2026 | QDKT | QDKT-007: PyInstaller chỉ là công cụ build, chủ dự án đồng ý | v1.0.0 |
| 02/12/2026 | C0 | Chủ dự án đồng ý cả phiếu theo đề xuất; QT-001, QT-003, QT-005 đến QT-009 đã xác nhận; đã xử lý LOI-005, LOI-006, cảnh báo CH-03 (phieu-chot/C0-phieu-hien-trang.md) | C0-01 |
| 02/12/2026 | C4 | Chủ dự án xác nhận nghiệm thu v1.0.0: UAT 12/12 kịch bản (Must 10/10), 7/7 mục bảo mật kiểm tay đạt, 0 lỗi; kết luận Chấp nhận; người thử ciro (ho-so/3-nghiem-thu/UAT.md) | v1.0.0 |
| 02/12/2026 | Tiếp nhận | Mốc sau xử lý: 39 test, phủ 80,1%, 0 lỗi kiểm tra, 0 lỗ hổng, 0 mục dọn code chặn; khi nhận có 0 test | 445b341 |
