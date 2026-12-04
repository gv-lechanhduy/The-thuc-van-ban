# Phụ lục kỹ thuật – Chuẩn hóa văn bản NĐ 30 và slide v1.0.0

Sinh tự động từ code commit `d4cab76`. Không sửa tay: sửa code rồi xuất lại.

## 1. Kiến trúc tổng thể (HLD)

| Mã | Quyết định | Lý do | Hệ quả |
| --- | --- | --- | --- |
| QDKT-001 | Chạy cục bộ trên 127.0.0.1, không CSDL, không tài khoản | Văn bản nội bộ không được rời máy; suy ra từ code | Không cần xác thực; không dùng được nhiều người trên một máy chủ chung |
| QDKT-002 | Một lớp xử lý api_core dùng chung cho FastAPI và Pyodide | Một mã nguồn chạy được cả hai nơi; suy ra từ code | Lõi không được phụ thuộc FastAPI |
| QDKT-003 | Cấu hình thể thức bằng YAML kế thừa | Thêm thể thức không cần sửa code; suy ra từ code | Cần kiểm tra giá trị khi nạp |
| QDKT-004 | Gói VBN1 (JSON và tệp nhị phân) thay cho base64 | Tiết kiệm bộ nhớ, dùng chung hai chế độ; suy ra từ code | Định dạng riêng, cần test |
| QDKT-005 | Lô lưu trong thư mục tạm của hệ điều hành, hết hạn 6 giờ | File lớn; suy ra từ code | Dữ liệu còn trên đĩa tới khi có lô mới dọn |
| QDKT-006 | Đóng gói .exe bằng PyInstaller hoặc chạy bằng .venv | Người dùng Windows không cài Python; suy ra từ code | .exe chưa ký số, có thể bị cảnh báo |
| QDKT-007 | PyInstaller chỉ là công cụ dựng .exe, đặt trong source/cong-cu-build, không nằm trong danh sách thư viện chạy | PyInstaller theo GPLv2 kèm ngoại lệ cho phép phân phối chương trình đã đóng gói theo giấy phép riêng; chủ dự án đồng ý ngày 02/12/2026 | Văn bản giấy phép PyInstaller phải đi kèm khi phân phối .exe (THIRD-PARTY-LICENSES.md) |

Cấu trúc mã nguồn:

```
source/
├── app/
│   ├── fonts/
│   │   ├── LICENSE-Liberation.txt
│   │   ├── LiberationSans-Bold.ttf
│   │   ├── LiberationSans-Regular.ttf
│   │   ├── LiberationSerif-Bold.ttf
│   │   └── LiberationSerif-Regular.ttf
│   ├── importers/
│   │   ├── __init__.py
│   │   ├── docx_reader.py
│   │   ├── doi_chieu.py
│   │   ├── phan_tich.py
│   │   └── pptx_reader.py
│   ├── profiles/
│   │   ├── dn_cong_van.yaml
│   │   ├── dn_noi_bo.yaml
│   │   ├── gd_tai_lieu.yaml
│   │   ├── gd_truong_hoc.yaml
│   │   ├── hd05_dang.yaml
│   │   ├── hd29_doan.yaml
│   │   ├── nd30.yaml
│   │   ├── qd933_cong_doan.yaml
│   │   ├── slide_action.yaml
│   │   ├── slide_ban_hang.yaml
│   │   ├── slide_bao_cao.yaml
│   │   ├── slide_chuan.yaml
│   │   ├── slide_hoc_thuat.yaml
│   │   ├── slide_thuyet_trinh.yaml
│   │   └── tt92_bqp.yaml
│   ├── renderers/
│   │   ├── __init__.py
│   │   ├── common.py
│   │   ├── cong_van.py
│   │   ├── slide_hoc_thuat.py
│   │   └── slide_master.py
│   ├── static/
│   │   ├── bridge.js
│   │   ├── index.html
│   │   └── pyodide_worker.js
│   ├── __init__.py
│   ├── anh_ky.py
│   ├── api_core.py
│   ├── ban_quyen.py
│   ├── hinh.py
│   ├── khung.py
│   ├── ky_tu_la.py
│   ├── lo.py
│   ├── loai_vb.py
│   ├── main.py
│   ├── pdf_tools.py
│   ├── profile.py
│   ├── ra_soat.py
│   ├── schemas.py
│   └── slide_lint.py
├── cong-cu-build/
│   └── cong-cu-build.txt
├── scripts/
│   └── build_site.py
├── tests/
│   └── test_api.py
```

## 2. Thiết kế dữ liệu (ERD)

_Không tìm thấy bảng dữ liệu trong code (SQL, Prisma, Django, SQLAlchemy, TypeORM)._

### Từ điển dữ liệu

_Không có._

## 3. Giao diện lập trình (API)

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

## 4. Dòng dữ liệu (DFD)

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

## 5. Màn hình (UI)

| Mã | Tên | Chức năng | Vai trò | API gọi | File trong code | Ảnh |
| --- | --- | --- | --- | --- | --- | --- |
| MH-001 | Văn bản | Đọc file, điền form, chọn thể thức, tạo file Word | Người dùng | API-001; API-002; API-003; API-004; API-005; API-006; API-007; API-008; API-009 | `app/static/index.html` | MH-001_1280.png, MH-001_360.png, MH-001_768.png |
| MH-002 | PDF | Phân tích và xử lý PDF | Người dùng | API-003; API-004; API-005; API-010; API-011 | `app/static/index.html` | MH-002_1280.png, MH-002_360.png, MH-002_768.png |
| MH-003 | Slide | Phân tích và chuẩn hóa slide | Người dùng | API-003; API-004; API-005; API-012; API-013 | `app/static/index.html` | MH-003_1280.png, MH-003_360.png, MH-003_768.png |
| MH-004 | Xử lý hàng loạt | Xử lý lô file, tải ZIP | Người dùng | API-014; API-015; API-016 | `app/static/index.html` | MH-004_1280.png, MH-004_360.png, MH-004_768.png |

## 6. Lịch sử thay đổi code

Các commit từ mốc tiếp nhận `445b341` đến v1.0.0 (mới nhất trên cùng, tối đa 300).

| Commit | Ngày | Tác giả | Nội dung |
| --- | --- | --- | --- |
| d4cab76 | 02/12/2026 | Thevancorp-1801808400 | Bỏ tên công cụ ngoài khỏi mã, dùng thư mục làm việc của Pyodide |
| f8fe707 | 02/12/2026 | Thevancorp-1801808400 | Bằng chứng v1.0.0 |
| 24d1e54 | 02/12/2026 | Thevancorp-1801808400 | Thiết kế: thêm thành phần công cụ build |
| a5182ee | 02/12/2026 | Thevancorp-1801808400 | Đồng bộ thiết kế với code: hằng tên khóa PDF, thành phần công cụ build |
| fc1a955 | 02/12/2026 | Thevancorp-1801808400 | Bỏ bằng chứng của các commit cũ để dựng lại |
| 5aebadb | 02/12/2026 | Thevancorp-1801808400 | Chốt C4: UAT chấp nhận; lọc cảnh báo thư viện trong test |
| e58f94d | 02/12/2026 | Thevancorp-1801808400 | UAT do người dùng điền |
| ec2ad94 | 02/12/2026 | Thevancorp-1801808400 | Bằng chứng v1.0.0 (chờ UAT): tài liệu bàn giao, phiếu UAT, hồ sơ nháp |
| 76b23dd | 02/12/2026 | Thevancorp-1801808400 | Thêm test KT-002, KT-006; chỉ tiêu phi chức năng theo mã đo được |
| 8333fe4 | 02/12/2026 | Thevancorp-1801808400 | Runtime cố định 3.13 |
| a1996f3 | 02/12/2026 | Thevancorp-1801808400 | PTD: gói phát hành là venv |
| b6463f7 | 02/12/2026 | Thevancorp-1801808400 | Sửa SHA1 không dùng cho bảo mật, bỏ ký tự điều khiển chiều chữ trong mã, tách công cụ build |
| f75c79d | 02/12/2026 | Thevancorp-1801808400 | Dọn code trước phát hành |
| ebc8c7e | 02/12/2026 | Thevancorp-1801808400 | Tiếp nhận: đưa mã nguồn vào source/ |
| 7fa8e88 | 02/12/2026 | Thevancorp-1801808400 | Ghi CH-01 |
| 344616b | 02/12/2026 | Thevancorp-1801808400 | Ghi email tác giả |
| 2e041ee | 02/12/2026 | Thevancorp-1801808400 | C0: bỏ render.yaml, cảnh báo profile chưa đối chiếu, xóa lô khi tắt ứng dụng |
| 42e8a19 | 02/12/2026 | Thevancorp-1801808400 | Gỡ dòng bỏ qua bằng chứng |
| 8a7480e | 02/12/2026 | Thevancorp-1801808400 | Bỏ bằng chứng tạm chứa đường dẫn máy chạy |
| ebed490 | 02/12/2026 | Thevancorp-1801808400 | Bằng chứng mốc sau tiếp nhận |
| dd6f6ab | 02/12/2026 | Thevancorp-1801808400 | Phiếu hiện trạng C0, cập nhật lỗi và nhật ký, sửa chữ trên giao diện |
| fdf222a | 02/12/2026 | Thevancorp-1801808400 | Thêm test rà soát form sai, bỏ qua DTZ011 có lý do |
| 1ab701f | 02/12/2026 | Thevancorp-1801808400 | Chuẩn hóa mã theo ruff, ghi lý do các quy tắc cố ý bỏ qua |
| 0358b3e | 02/12/2026 | Thevancorp-1801808400 | Thêm test chữ ký tác giả và gói dữ liệu hỏng |
| fa5b991 | 02/12/2026 | Thevancorp-1801808400 | Dọn code chặn, thêm test phủ Word, PDF, slide, lô; hồ sơ thiết kế đủ |
| f24bd4b | 02/12/2026 | Thevancorp-1801808400 | Hồ sơ thiết kế dựng lại từ code; test mang mã KT; sửa cảnh báo sai về chữ V/v; gắn mã API, MH, GT vào code |
| 6a2bdde | 02/12/2026 | Thevancorp-1801808400 | Bỏ khung hồ sơ trống chưa dùng |
| de63346 | 02/12/2026 | Thevancorp-1801808400 | Kiểm tra và hoàn thiện: bộ test API, dọn code thừa, chặn file quá lớn sớm, khóa phiên bản thư viện |
| f8f3012 | 02/12/2026 | Thevancorp-1801808400 | Tiếp nhận: bản gốc nhận từ chủ dự án |
