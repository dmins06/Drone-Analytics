# Ngữ Cảnh Dự Án (Project Context — P05)

> **Cập nhật lần cuối:** 2026-12-16  
> **Người quản lý:** M1 — Lê Hoàng Duy Minh (Team Leader & Data Engineer)  
> **Vai trò điều phối:** Lead Orchestrator (chỉ Orchestrator cập nhật file này và `TASK_PROGRESS.md`)

---

## 1. Thông tin định danh dự án

- **Project ID:** `P05`
- **Project Name:** Drone Analytics
- **Tiêu đề tiếng Việt:** Phân tích xu hướng ứng dụng Drone trong giao thông và Logistics
- **Tiêu đề tiếng Anh:** Trend Analysis of Drone Applications in Transportation and Logistics
- **Repository:** https://github.com/dmins06/Drone-Analytics
- **Bảng phân công gốc:** https://docs.google.com/spreadsheets/d/1IsOjiA2-948U5CaV-m8kTPZ7QXKEAoXFwEeupdOVjTc/edit

---

## 2. Công nghệ sử dụng (Technology Stack)

- **Python:** 3.11+ (CI chạy trên 3.11 và 3.12; môi trường cục bộ `.venv` đang dùng Python 3.13.15)
- **Xử lý dữ liệu & Kiểm định lược đồ:** `pandas>=2.2.0`, `numpy>=1.26.0`, `pandera>=0.20.0`, `pyarrow>=15.0.0`
- **HTTP & Cấu hình:** `requests>=2.31.0`, `python-dotenv>=1.0.0`
- **Trực quan hóa & Dashboard:** `plotly>=5.20.0`, `streamlit>=1.35.0`
- **Kiểm thử, Notebook & Linting:** `pytest>=8.0.0`, `pytest-cov>=5.0.0`, `jupyter>=1.0.0`, `ipykernel>=6.29.0`, `ruff>=0.4.0`
- **Định dạng lưu trữ:** CSV (bắt buộc) & Parquet (tùy chọn với `--parquet`)

---

## 3. Kiến trúc hệ thống (Architecture)

Dự án áp dụng kiến trúc **3 tập dữ liệu độc lập** (`applications`, `performance`, `market`) theo nguyên tắc **provenance-first**:

1. **Extract (`src/ingestion.py`):** Đọc CSV UTF-8 từ `data/raw/` (hoặc `data/sample/` khi `--sample`), chuẩn hóa header, kiểm tra đủ cột theo `src/schemas.py`, ghi nhận metadata nhập liệu.
2. **Clean & Transform (`src/cleaning.py`, `src/transformation.py`):** Quy đổi hậu tố đơn vị hiệu năng về `kg`, `km`, `min` (có ghi chú vào `notes`); chuẩn hóa khoảng trắng, danh mục chuẩn, tên quốc gia/ISO-2/khu vực; ép kiểu số nullable (`Int64`, `float64`) **không tự thay `NaN` bằng `0`**; phát hiện trùng lặp khóa chính; tách tập lịch sử và dự báo thị trường (`is_forecast`).
3. **Validate (`src/validation.py`, `src/schemas.py`):** Áp dụng quy tắc nghiệp vụ từng tập dữ liệu + Pandera schema validation; xuất bản ghi không hợp lệ ra `data/interim/rejected_<dataset>.csv` kèm cột `validation_errors`; chặn dữ liệu tổng hợp (`synthetic_test` / `SYNTH-*`) ở chế độ production.
4. **Load & QA Reporting (`src/pipeline.py`, `src/quality_report.py`):** Xuất dữ liệu hợp lệ ra `data/processed/*.csv` (và `.parquet` nếu bật `--parquet`); tạo báo cáo chất lượng `.json` và `.md` tại `reports/quality/`.

---

## 4. Trạng thái hiện tại theo Vòng đời Khoa học Dữ liệu 7 bước

> **Nguyên tắc phân biệt:** Tách biệt rõ **Sẵn sàng hạ tầng (Infrastructure Readiness)** với **Hoàn thành nghiên cứu thực tế (Actual Research Completion)**.

| Bước | Tên bước | Hạ tầng kỹ thuật | Tiến độ nghiên cứu thực tế |
|---|---|---|---|
| **1** | Research Scope Definition (`T01`) | Hoàn chỉnh tài liệu đề xuất trong `docs/research_scope.md` | `IN_PROGRESS` — Đang chờ 5 thành viên phê duyệt (`PENDING_APPROVAL`) |
| **2** | Data Collection (`T02` + M2/M3/M4) | Hoàn chỉnh Data Dictionary, 3 CSV templates, hướng dẫn thu thập & đánh giá nguồn | `IMPLEMENTED` (phần khung M1) / Chờ M2, M3, M4 thu thập dữ liệu thật vào `data/raw/` |
| **3** | Data Cleaning & Validation (`T09` + QA) | Pipeline ETL & kiểm định tự động hoàn chỉnh, 29/29 test pass | `BLOCKED` — Đang chờ dữ liệu thật từ M2, M3, M4 tại `data/raw/` |
| **4** | Exploratory Data Analysis (M2/M3/M4) | Thư mục `notebooks/` & hướng dẫn bàn giao sẵn sàng | `NOT_STARTED` — Phụ thuộc đầu ra Bước 2 & Bước 3 |
| **5** | Predictive Modeling (Có điều kiện) | Đã định nghĩa Cổng kiểm định khả thi 4 tiêu chí trong `docs/research_scope.md` | `NOT_STARTED` — Chỉ thực hiện nếu dữ liệu thật đạt ngưỡng thống kê sau Bước 3 & 4 |
| **6** | Data Visualization (`T15` + M5) | Thư mục `pages/`, hợp đồng schema và `data/sample/` sẵn sàng cho M5 dựng UI | `BLOCKED` — Đang chờ M5 phát triển Dashboard và dữ liệu thật từ `data/processed/` |
| **7** | Research Report (`T16`, `T17`) | Git workflow, PR/Issue templates & CI workflow hoàn chỉnh | `BLOCKED` (`T16`) / `IN_PROGRESS` (`T17`) — Chờ kết quả nghiên cứu & sản phẩm tích hợp cuối kỳ |

---

## 5. Công việc đã hoàn thành & Đang chờ

### Đã hoàn thành (Hạ tầng M1 & Tài liệu nền tảng)
- Khởi tạo đầy đủ cấu trúc repository, `.gitignore`, `.env.example`, `requirements.txt`, `requirements-dev.txt`, `CONTRIBUTING.md`.
- Tài liệu nghiên cứu & nguồn dữ liệu: `docs/research_scope.md` (bản đề xuất đã audit đầy đủ), `docs/methodology.md` (tổ chức theo vòng đời 7 bước), `docs/data_sources.md` (10 nguồn đã xác minh cổng truy cập + danh sách ứng viên chưa xác minh), `docs/data_collection_guide.md`.
- Thiết kế dữ liệu (`T02`): `docs/data_dictionary.md`, `src/schemas.py`, `data/templates/{applications,performance,market}_template.csv` (0 dòng), `data/sample/{applications,performance,market}_sample.csv` (gắn nhãn `SYNTHETIC`).
- Pipeline ETL & QA (`T09`, `T15` phần dữ liệu): `src/{config,schemas,ingestion,cleaning,transformation,validation,quality_report,pipeline}.py`.
- Bộ kiểm thử tự động: `tests/{conftest,test_ingestion_cleaning,test_validation_transformation,test_pipeline_quality,test_schema_doc_consistency}.py`.
- Quy trình GitHub & bàn giao: `docs/git_workflow.md`, `docs/team_handover.md`, `README.md`, `.github/workflows/ci.yml`, PR/Issue templates.
- Hệ thống checkpoint đa Agent trong `checkpoints/`.

### Đang chờ (Pending Tasks)
- Phê duyệt nhóm (`M1`–`M5`) cho phạm vi nghiên cứu Bước 1 (`T01`).
- Thu thập dữ liệu thật vào `data/raw/*.csv` bởi M2, M3, M4.
- Chạy pipeline Bước 3 (`T09`) trên dữ liệu thật để tạo `data/processed/*.csv`.
- Phân tích EDA trong `notebooks/` (M2, M3, M4) và đánh giá Cổng kiểm định Bước 5.
- Xây dựng Streamlit Dashboard trong `pages/` (M5) và kiểm định QA tổng thể (`T15`).
- Tổng hợp báo cáo nghiên cứu (`T16`) và hỗ trợ demo/GitHub cuối kỳ (`T17`).

---

## 6. Quyết định quan trọng & Trạng thái `PENDING_APPROVAL`

1. **Kiến trúc đã chốt cho hạ tầng:** Tách 3 dataset độc lập (`applications`, `performance`, `market`); không gộp chung đơn vị phân tích; không điền `0` cho giá trị số bị thiếu; tách riêng tập mẫu `SYNTHETIC` khỏi `data/processed/`.
2. **Các quyết định đang chờ nhóm phê duyệt (`PENDING_APPROVAL` trong `docs/research_scope.md`):**
   - Giai đoạn nghiên cứu `2015–2026`.
   - Phạm vi địa lý Toàn cầu kèm góc nhìn Việt Nam và Đông Nam Á khi đủ bằng chứng.
   - Đối tượng trọng tâm (dân sự) và tiêu chí loại trừ quân sự/giải trí/nông nghiệp không gắn vận tải.
   - 4 nhóm ứng dụng chuẩn (`cargo`, `traffic`, `surveying`, `rescue`).
   - 7 câu hỏi nghiên cứu (`RQ1`–`RQ7`) và phân công tương ứng.
   - Cổng kiểm định khả thi 4 tiêu chí cho Bước 5 (Predictive Modeling) và quy tắc fallback `SKIPPED / NOT FEASIBLE`.

---

## 7. Vấn đề đã biết & Lưu ý (Known Issues & Constraints)

- **Chưa có dữ liệu thật tại `data/raw/`:** Khi chạy `python -m src.pipeline --input-dir data/raw --output-dir data/processed`, CLI sẽ trả về mã lỗi `1` cùng thông báo `[ACTION REQUIRED]` — đây là hành vi mong đợi cho đến khi M2, M3, M4 bàn giao dữ liệu.
- **Hai điểm diễn đạt nhỏ trong `docs/data_dictionary.md` (do QA Agent ghi nhận trong `checkpoints/qa_agent.md`):**
  1. Dòng 98 (`market.currency`) viết `value_unit` là `units`, trong khi `VALUE_UNITS` trong `src/config.py` dùng `unit`, `count`, `thousands_of_units`.
  2. Dòng 70 (`performance.currency`) ghi regex `^[A-Z]{3}$`, trong khi `src/schemas.py` dùng chung `ISO_CURRENCY_REGEX = r"^([A-Z]{3}|COUNT)$"`.
  *(Không ảnh hưởng kiểm định code hiện tại; có thể đồng bộ câu chữ nhẹ nếu M1 muốn.)*
- **Hạn chế nguồn dữ liệu:** Chi phí vận hành (`operating_cost`), doanh thu thị trường (`revenue`) và dữ liệu định lượng Việt Nam có độ sẵn có thấp/chưa xác minh; cần ưu tiên chỉ số thay thế đã nêu trong `docs/data_sources.md`.
- **Không tự ý push lên GitHub:** Toàn bộ thay đổi hiện giữ ở local để người dùng rà soát và phê duyệt.

---

## 8. Nhật ký Checkpoint (`checkpoints/`)

- `checkpoints/research_agent.md` — Audit Bước 1 & tái cấu trúc `docs/methodology.md`.
- `checkpoints/documentation_agent.md` — Biên soạn `docs/team_handover.md` & `README.md`.
- `checkpoints/qa_agent.md` — Kiểm toán nhất quán chéo & `tests/test_schema_doc_consistency.py`.
- `checkpoints/orchestrator.md` — Tổng hợp tích hợp toàn dự án và hướng dẫn tiếp tục.

---

## 9. Hành động tiếp theo khuyến nghị cho M1

1. Rà soát toàn bộ tài liệu và mã nguồn hiện có, sau đó tổ chức họp nhanh với **M2, M3, M4, M5** để phê duyệt chính thức `docs/research_scope.md` (`T01`).
2. Sau khi được người dùng cho phép, tạo commit chuẩn Conventional Commits và thiết lập các nhánh `develop` / `feature/*` lên GitHub.
3. Gửi `docs/team_handover.md` và `data/templates/` cho M2, M3, M4, M5 bắt đầu Bước 2 (thu thập dữ liệu thật) và dựng khung UI Streamlit.
