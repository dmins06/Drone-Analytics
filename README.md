# P05 — Drone Analytics

**Tiêu đề tiếng Việt:** Phân tích xu hướng ứng dụng Drone trong giao thông và Logistics  
**Tiêu đề tiếng Anh:** Trend Analysis of Drone Applications in Transportation and Logistics  
**Repository:** [https://github.com/dmins06/Drone-Analytics](https://github.com/dmins06/Drone-Analytics)

---

## 1. Tổng quan dự án (Project Overview)

**P05 — Drone Analytics** là dự án Khoa học Dữ liệu nghiên cứu có hệ thống xu hướng ứng dụng thiết bị bay không người lái (Drone / UAS — Unmanned Aircraft Systems) trong lĩnh vực **giao thông và logistics dân sự** giai đoạn **2015–2026** (phạm vi toàn cầu, kèm góc nhìn bối cảnh **Việt Nam và Đông Nam Á** ở những nội dung có đủ bằng chứng dữ liệu).

Dự án áp dụng kiến trúc **3 tập dữ liệu độc lập** (`applications`, `performance`, `market`) gắn chặt nguyên tắc **provenance-first** (mọi bản ghi đều có nguồn gốc kiểm chứng được) nhằm tránh trộn lẫn các đơn vị phân tích khác nhau (dự án triển khai, quan sát hiệu năng theo mẫu drone, và quan sát thị trường vĩ mô).

---

## 2. Mục tiêu nghiên cứu & Vòng đời Khoa học Dữ liệu 7 bước

### 2.1. Ba nhánh phân tích & Câu hỏi nghiên cứu đề xuất (`PENDING_APPROVAL`)

> **Lưu ý trạng thái Bước 1:** Phạm vi nghiên cứu và 7 câu hỏi nghiên cứu (RQ1–RQ7) trong [docs/research_scope.md](docs/research_scope.md) hiện đang ở trạng thái **`PENDING_APPROVAL`** (chờ cả 5 thành viên M1–M5 thống nhất phê duyệt).

1. **Nhánh 1 — Ứng dụng triển khai (`applications`, M2):**
   - **RQ1:** Xu hướng ứng dụng drone trong giao thông và logistics thay đổi ra sao trong giai đoạn 2015–2026?
   - **RQ2:** Nhóm ứng dụng nào (`cargo`, `traffic`, `surveying`, `rescue`) phổ biến nhất?
   - **RQ3:** Các quốc gia và khu vực nào có nhiều dự án/triển khai được ghi nhận nhất?
2. **Nhánh 2 — Hiệu năng vận hành (`performance`, M3):**
   - **RQ4:** Năng lực vận hành và giới hạn kỹ thuật chính (`payload_kg`, `flight_range_km`, `flight_duration_min`, `operating_cost`) của drone là gì?
   - **RQ5:** Hiệu năng thay đổi ra sao giữa các nhóm ứng dụng và giữa thông số nhà sản xuất (`manufacturer_specification`) với thực nghiệm/thực địa (`controlled_experiment`, `field_observation`)?
3. **Nhánh 3 — Thị trường & Bối cảnh Việt Nam (`market` & Toàn nhóm, M4 + M1–M5):**
   - **RQ6:** Thị trường drone giao thông & logistics phát triển như thế nào (tách biệt số liệu lịch sử và dự báo)?
   - **RQ7:** Cơ hội và rào cản chính khi ứng dụng drone trong giao thông & logistics tại Việt Nam là gì?

### 2.2. Trạng thái theo Vòng đời Khoa học Dữ liệu 7 bước

Bảng dưới đây tách biệt rõ **Sẵn sàng hạ tầng (Infrastructure Readiness)** và **Hoàn thành nghiên cứu (Research Completion)** để phản ánh trung thực tiến độ hiện tại:

| Bước | Giai đoạn | Sẵn sàng hạ tầng (Infrastructure Readiness) | Hoàn thành nghiên cứu (Research Completion) |
|---|---|---|---|
| **1** | **Business Understanding & Scope** | **Sẵn sàng:** Đã soạn [docs/research_scope.md](docs/research_scope.md) với đề xuất phạm vi, 4 nhóm ứng dụng, 6 đơn vị phân tích và RQ1–RQ7. | **`PENDING_APPROVAL`:** Đang chờ toàn bộ nhóm (M1–M5) rà soát và phê duyệt chính thức. |
| **2** | **Data Acquisition & Feasibility** | **Sẵn sàng:** Đã hoàn thiện [docs/data_sources.md](docs/data_sources.md), [docs/data_collection_guide.md](docs/data_collection_guide.md), [docs/data_dictionary.md](docs/data_dictionary.md) và 3 CSV templates trong `data/templates/`. | **Chờ thực hiện:** M2, M3, M4 chưa nộp dữ liệu thật vào `data/raw/`. |
| **3** | **Data Engineering, Cleaning & Validation** | **Sẵn sàng:** Đã hoàn thiện module ETL (`src/`), lược đồ Pandera (`src/schemas.py`), báo cáo chất lượng (`src/quality_report.py`) và 29 bài kiểm thử tự động pass. | **Chờ thực hiện:** Chưa chạy trên dữ liệu thật do `data/raw/` chưa có file đầu vào từ M2–M4. |
| **4** | **Exploratory Data Analysis (EDA)** | **Sẵn sàng:** Đã chuẩn bị thư mục `notebooks/` và quy trình bàn giao trong [docs/team_handover.md](docs/team_handover.md). | **Chờ thực hiện:** M2, M3, M4 thực hiện notebook phân tích sau khi có `data/processed/*.csv`. |
| **5** | **Modeling & Advanced Analytics** | **Sẵn sàng (Quy tắc cổng kiểm định):** Đã xác định rõ điều kiện thực thi trong phương pháp luận và tài liệu bàn giao M4. | **Cổng có điều kiện (Conditional Gate):** Chỉ triển khai mô hình dự báo/suy diễn nếu dữ liệu thật đạt đủ cỡ mẫu và tính đồng nhất; nếu không sẽ dùng phân tích xu hướng mô tả & chỉ số thay thế. |
| **6** | **Data Visualization & Dashboard** | **Sẵn sàng:** Đã chuẩn bị thư mục `pages/`, hợp đồng schema và bộ dữ liệu mẫu `data/sample/` cho M5 dựng UI an toàn. | **Chờ thực hiện:** M5 xây dựng ứng dụng Streamlit & kết nối `data/processed/*.csv`. |
| **7** | **Deployment, Report & Presentation** | **Sẵn sàng:** Đã thiết lập Git workflow ([docs/git_workflow.md](docs/git_workflow.md)), PR/Issue templates và GitHub Actions CI (`.github/workflows/ci.yml`). | **Chờ thực hiện:** Tổng hợp kết quả nghiên cứu cuối kỳ, demo dashboard và hoàn thiện báo cáo. |

---

## 3. Phân công thành viên (Team Responsibilities)

Chi tiết đầu vào, đầu ra, quy tắc và tiêu chí nghiệm thu của từng thành viên được quy định trong [docs/team_handover.md](docs/team_handover.md).

| Thành viên | Vai trò | Nhánh làm việc | Trách nhiệm chính |
|---|---|---|---|
| **M1** | Team Leader & Data Engineer | `feature/m1-data-engineering` | Thiết kế kiến trúc 3 dataset, từ điển dữ liệu, Pandera schemas, pipeline ETL, báo cáo chất lượng dữ liệu, kiểm thử, CI và review PR. |
| **M2** | Drone Application Data Analyst | `feature/m2-applications` | Thu thập & chuẩn hóa `data/raw/applications.csv` (1 dòng = 1 dự án), chạy QA cục bộ, phân tích RQ1–RQ3 trong `notebooks/`. |
| **M3** | Drone Performance Data Analyst | `feature/m3-performance` | Thu thập & chuẩn hóa `data/raw/performance.csv` (phân tách `measurement_type`, đơn vị `kg`/`km`/`min`, chi phí vận hành), phân tích RQ4–RQ5 trong `notebooks/`. |
| **M4** | Market Research Analyst | `feature/m4-market` | Thu thập & chuẩn hóa `data/raw/market.csv` (tách biệt `is_forecast`, tính nhất quán `market_segment`, `yoy`/`cagr`), phân tích RQ6 & đánh giá cổng Bước 5. |
| **M5** | Streamlit Dashboard Developer | `feature/m5-dashboard` | Xây dựng ứng dụng Streamlit đa trang trong `pages/`, dựng UI bằng `data/sample/` kèm banner cảnh báo mẫu, sau đó tích hợp `data/processed/*.csv`. |

---

## 4. Kiến trúc hệ thống (Architecture)

Luồng xử lý dữ liệu tổng thể của dự án tách biệt rõ dữ liệu thô bất biến (`data/raw/`), tầng xử lý ETL & kiểm định (`src/`), dữ liệu chuẩn hóa (`data/processed/`), và lớp hiển thị (`Streamlit Dashboard`), đồng thời giữ các bản ghi lỗi (`data/interim/rejected_*.csv`) và báo cáo chất lượng (`reports/quality/`) để minh bạch kiểm toán:

```mermaid
flowchart LR
    A["Data sources"] --> B["Raw datasets"]
    B --> C["ETL"]
    C --> D["Validation"]
    D --> E["Processed datasets"]
    E --> F["Streamlit Dashboard"]
```

- **Chi tiết kỹ thuật pipeline (`src/pipeline.py`):**
  1. **Extract (`src/ingestion.py`):** Đọc CSV UTF-8, chuẩn hóa header, kiểm tra đủ cột bắt buộc theo `src/schemas.py`.
  2. **Transform & Clean (`src/transformation.py`, `src/cleaning.py`):** Quy đổi hậu tố đơn vị hiệu năng sang `kg`, `km`, `min`; chuẩn hóa khoảng trắng, danh mục, tên quốc gia/ISO-2/khu vực; ép kiểu số nullable (`Int64`, `float`) mà **không thay `NaN` bằng `0`**; giữ nguyên thông tin nguồn gốc (`provenance`).
  3. **Validation (`src/validation.py` & `src/schemas.py`):** Kiểm tra trùng khóa chính, quy tắc miền giá trị, cặp tọa độ, ràng buộc `operating_cost`/`currency`/`cost_basis`, ràng buộc `is_forecast`/`forecast_base_year`, `cagr`, chặn dữ liệu `synthetic_test`/`SYNTH-*` ở chế độ production, và chạy **Pandera** schema validation.
  4. **Load & Quality Reporting (`src/pipeline.py`, `src/quality_report.py`):** Xuất dữ liệu hợp lệ ra `data/processed/*.csv` (và tùy chọn `.parquet`), tách `data/interim/market_historical.csv` & `market_forecast.csv`, lưu bản ghi lỗi ra `data/interim/rejected_*.csv`, và sinh báo cáo chất lượng `.json`/`.md` tại `reports/quality/`.

---

## 5. Công nghệ sử dụng (Technology Stack)

Danh sách thư viện khớp trực tiếp với [requirements.txt](requirements.txt) và [requirements-dev.txt](requirements-dev.txt):

- **Ngôn ngữ & Môi trường:** Python 3.11+ (CI kiểm thử trên Python 3.11 và 3.12; môi trường cục bộ đã xác minh trên Python 3.13)
- **Xử lý dữ liệu & Kiểm định schema:** `pandas>=2.2.0`, `numpy>=1.26.0`, `pandera>=0.20.0`, `pyarrow>=15.0.0`
- **Thu thập & Cấu hình:** `requests>=2.31.0`, `python-dotenv>=1.0.0`
- **Trực quan hóa & Dashboard:** `plotly>=5.20.0`, `streamlit>=1.35.0`
- **Kiểm thử, Notebook & Chất lượng mã nguồn (`requirements-dev.txt`):** `pytest>=8.0.0`, `pytest-cov>=5.0.0`, `jupyter>=1.0.0`, `ipykernel>=6.29.0`, `ruff>=0.4.0`

---

## 6. Cấu trúc thư mục (Repository Structure)

```text
Drone-Analytics/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── data_collection.md
│   │   ├── data_quality.md
│   │   └── feature_request.md
│   ├── pull_request_template.md
│   └── workflows/
│       └── ci.yml
├── checkpoints/
│   ├── documentation_agent.md
│   ├── orchestrator.md
│   ├── qa_agent.md
│   └── research_agent.md
├── data/
│   ├── interim/                  # Bản ghi bị từ chối, file tách lịch sử/dự báo, sample_processed/
│   ├── processed/                # Đầu ra chuẩn hóa chính thức (chỉ chứa .gitkeep trước khi có dữ liệu thật)
│   ├── raw/                      # Dữ liệu thô do M2/M3/M4 nộp
│   ├── sample/                   # Dữ liệu mẫu tổng hợp (SYNTHETIC) dùng cho kiểm thử & dựng UI
│   │   ├── README.md
│   │   ├── applications_sample.csv
│   │   ├── market_sample.csv
│   │   └── performance_sample.csv
│   └── templates/                # CSV template 0 dòng chuẩn cột cho M2/M3/M4
│       ├── applications_template.csv
│       ├── market_template.csv
│       └── performance_template.csv
├── docs/
│   ├── data_collection_guide.md
│   ├── data_dictionary.md
│   ├── data_sources.md
│   ├── git_workflow.md
│   ├── methodology.md
│   ├── research_scope.md
│   └── team_handover.md
├── notebooks/                    # Notebook EDA & phân tích của M2, M3, M4
├── pages/                        # Các trang Streamlit Dashboard của M5
├── reports/
│   └── quality/                  # Báo cáo chất lượng dữ liệu (.json và .md)
├── src/
│   ├── __init__.py
│   ├── cleaning.py
│   ├── config.py
│   ├── ingestion.py
│   ├── pipeline.py
│   ├── quality_report.py
│   ├── schemas.py
│   ├── transformation.py
│   └── validation.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_ingestion_cleaning.py
│   ├── test_pipeline_quality.py
│   ├── test_schema_doc_consistency.py
│   └── test_validation_transformation.py
├── .env.example
├── CONTRIBUTING.md
├── PROJECT_CONTEXT.md
├── README.md
├── TASK_PROGRESS.md
├── requirements-dev.txt
└── requirements.txt
```

---

## 7. Hướng dẫn cài đặt (Installation)

```bash
# 1. Clone repository
git clone https://github.com/dmins06/Drone-Analytics.git
cd Drone-Analytics

# 2. Tạo và kích hoạt môi trường ảo Python
python3 -m venv .venv
source .venv/bin/activate        # Trên Windows: .venv\Scripts\activate

# 3. Cài đặt dependencies đầy đủ (bao gồm pytest, ruff, jupyter)
pip install --upgrade pip
pip install -r requirements-dev.txt

# (Tùy chọn) Tạo file .env cục bộ nếu cần tùy chỉnh đường dẫn dữ liệu
cp .env.example .env
```

*(Nếu chỉ chạy pipeline hoặc Streamlit ở môi trường runtime tối giản, có thể dùng `pip install -r requirements.txt`.)*

---

## 8. Thực thi Pipeline dữ liệu (Data Pipeline Execution)

### Chế độ Production (dữ liệu nghiên cứu thật từ `data/raw/`)
```bash
python -m src.pipeline --input-dir data/raw --output-dir data/processed
```
- Để xuất thêm định dạng Parquet:
  ```bash
  python -m src.pipeline --input-dir data/raw --output-dir data/processed --parquet
  ```
- Để chạy riêng từng tập dữ liệu (ví dụ khi chỉ mới có `applications.csv`):
  ```bash
  python -m src.pipeline --datasets applications --input-dir data/raw --output-dir data/processed
  ```

### Chế độ Synthetic Sample (kiểm thử pipeline & hỗ trợ M5 dựng UI)
```bash
python -m src.pipeline --sample
```
Hoặc kèm xuất Parquet:
```bash
python -m src.pipeline --sample --parquet
```
- Chế độ `--sample` đọc dữ liệu tổng hợp từ `data/sample/` và ghi đầu ra vào `data/interim/sample_processed/` — **hệ thống chủ động chặn ghi vào `data/processed/`** để không làm nhiễm dữ liệu nghiên cứu thật.

---

## 9. Kiểm thử & Kiểm tra chất lượng mã nguồn (Testing & Linting)

Chạy toàn bộ unit/integration tests và kiểm tra lint trước khi mở Pull Request:

```bash
# Chạy kiểm thử Pytest
python -m pytest -v

# Kiểm tra style & lint bằng Ruff
ruff check src tests
```

---

## 10. Tóm tắt nguồn dữ liệu đã xác minh (Verified Data Sources)

Dự án chỉ trích dẫn các cổng dữ liệu và tài liệu đã được kiểm tra truy cập thực tế trong [docs/data_sources.md](docs/data_sources.md). Dưới đây là danh mục 10 cổng/nguồn đã xác minh cổng truy cập:

| Nhóm nguồn | Nguồn tiêu biểu (xem URL & chi tiết trong `docs/data_sources.md`) | Tập dữ liệu liên quan |
|---|---|---|
| **Cơ quan hàng không & Chính phủ** | FAA — UAS Data Delivery System (UDDS), FAA — Aerospace Forecasts, EASA — Drones & Air Mobility, ICAO — UAS Toolkit | `applications`, `market` |
| **Tổ chức quốc tế & Dữ liệu mở** | World Bank — Documents & Reports / OKR, US Open Data Portal (`Data.gov`), European Data Portal (`data.europa.eu`) | `applications`, `performance`, `market` |
| **Nhà sản xuất & Doanh nghiệp vận hành** | DJI Official Product Specifications (ví dụ: DJI FlyCart 30), Zipline Official Website, Wing Official Website | `applications`, `performance` |

> Các nguồn ứng viên khác (bài báo khoa học bình duyệt, báo cáo thị trường công khai, văn bản pháp lý tại Việt Nam) hiện được gắn nhãn `UNVERIFIED CANDIDATE` trong [docs/data_sources.md](docs/data_sources.md) để M2, M3, M4 tự xác minh URL cụ thể khi thu thập dữ liệu.

---

## 11. Hạn chế nghiên cứu (Research Limitations)

1. **Chênh lệch điều kiện đo hiệu năng:** Thông số nhà sản xuất (`manufacturer_specification`) phản ánh điều kiện thử nghiệm lý tưởng và thường cao hơn hiệu năng thực địa (`field_observation`). Do đó không thể gộp trung bình chung các loại đo lường.
2. **Độ sẵn có thấp của dữ liệu chi phí & thị trường công khai:** Chi phí vận hành thực tế (`operating_cost`) ít được doanh nghiệp công bố chi tiết; nhiều báo cáo thị trường chuyên sâu bị giới hạn trả phí (paywall) và có định nghĩa phân khúc khác nhau giữa các đơn vị nghiên cứu.
3. **Tính không đồng nhất về tiền tệ & định nghĩa phân khúc:** Số liệu thị trường hoặc chi phí có thể dùng các đơn vị tiền tệ và bội số khác nhau; pipeline giữ nguyên `currency` gốc thay vì tự quy đổi khi thiếu tỷ giá chuẩn hóa.
4. **Khoảng trống dữ liệu định lượng tại Việt Nam:** Số liệu định lượng công khai riêng cho thị trường drone logistics Việt Nam còn hạn chế, cần kết hợp phân tích khung pháp lý và ghi nhận minh bạch các khoảng trống dữ liệu.
5. **Điều kiện mô hình hóa ở Bước 5:** Các mô hình dự báo/suy diễn chỉ được thực hiện nếu dữ liệu thu thập thật đáp ứng đủ cỡ mẫu và tính đồng nhất.

---

## 12. Trạng thái hiện tại của dự án (Current Project Status)

- **Đã hoàn thành (Hạ tầng kỹ thuật — M1):** Thiết kế kiến trúc 3 dataset độc lập, tài liệu phương pháp luận & hướng dẫn thu thập, 3 CSV templates, bộ dữ liệu mẫu tổng hợp `data/sample/`, pipeline ETL & kiểm định Pandera (`src/`), báo cáo chất lượng tự động, CI workflow, và bộ kiểm thử `29/29` test cases pass cùng `ruff check src tests` sạch lỗi.
- **Đang chờ thực hiện:**
  - Chốt phê duyệt phạm vi nghiên cứu Bước 1 (`PENDING_APPROVAL` tại [docs/research_scope.md](docs/research_scope.md)).
  - M2, M3, M4 thu thập dữ liệu thật vào `data/raw/` và phân tích trong `notebooks/`.
  - M5 xây dựng Streamlit Dashboard trong `pages/` (khởi đầu với dữ liệu mẫu kèm banner cảnh báo, sau đó kết nối `data/processed/*.csv`).
