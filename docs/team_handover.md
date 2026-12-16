# Tài Liệu Bàn Giao Công Việc Nhóm (Team Handover — P05)

> **Dự án:** P05 — Drone Analytics (*Phân tích xu hướng ứng dụng Drone trong giao thông và Logistics*)  
> **Phạm vi tài liệu:** Hướng dẫn bàn giao chi tiết cho **M2**, **M3**, **M4**, và **M5**  
> **Phụ trách kiến trúc & kiểm định dữ liệu:** M1 — Data Engineer  
> **Tài liệu tham chiếu bắt buộc:**
> - [Từ điển dữ liệu (Data Dictionary)](data_dictionary.md)
> - [Hướng dẫn thu thập dữ liệu (Data Collection Guide)](data_collection_guide.md)
> - [Danh mục nguồn dữ liệu (Data Sources)](data_sources.md)
> - [Phạm vi nghiên cứu (Research Scope)](research_scope.md) *(lưu ý: đang chờ nhóm phê duyệt — `PENDING_APPROVAL`)*
> - [Phương pháp luận & Kiến trúc dữ liệu (Methodology)](methodology.md)
> - [Quy trình Git & GitHub (Git Workflow)](git_workflow.md)
> - Lược đồ kiểm định máy đọc: [src/schemas.py](../src/schemas.py) | Cấu hình chuẩn: [src/config.py](../src/config.py) | Pipeline ETL: [src/pipeline.py](../src/pipeline.py)

---

## Tổng quan phối hợp giữa M1 và M2–M5

Hệ thống dữ liệu của dự án được thiết kế theo **3 tập dữ liệu độc lập** (`applications`, `performance`, `market`) nhằm giữ nguyên đơn vị phân tích của từng nhánh nghiên cứu. Toàn bộ dữ liệu thật do **M2, M3, M4** thu thập theo template chuẩn tại `data/templates/`, nộp vào `data/raw/` qua Pull Request từ nhánh `feature/*` vào `develop`, được pipeline tại `src/pipeline.py` làm sạch và kiểm định bằng Pandera trước khi xuất ra `data/processed/` cho **M5** tích hợp lên Streamlit Dashboard.

| Thành viên | Vai trò | Nhánh Git | Đầu ra chính |
|---|---|---|---|
| **M2** | Drone Application Data Analyst | `feature/m2-applications` | `data/raw/applications.csv` + notebook phân tích ứng dụng (`notebooks/`) |
| **M3** | Drone Performance Data Analyst | `feature/m3-performance` | `data/raw/performance.csv` + notebook phân tích hiệu năng (`notebooks/`) |
| **M4** | Market Research Analyst | `feature/m4-market` | `data/raw/market.csv` + notebook phân tích thị trường (`notebooks/`) |
| **M5** | Streamlit Dashboard Developer | `feature/m5-dashboard` | Ứng dụng Streamlit & các trang trong `pages/` |

---

## 1. Bàn giao cho M2 — Drone Application Data Analyst

### 1.1. Đầu vào (Input)
- **Template chuẩn (0 dòng dữ liệu):** `data/templates/applications_template.csv`
- **Tài liệu hướng dẫn:** `docs/data_dictionary.md` (Mục 1), `docs/data_collection_guide.md` (Mục 4.1), `docs/data_sources.md`, `docs/research_scope.md` (RQ1, RQ2, RQ3, RQ7).
- **Dữ liệu tham khảo cấu trúc (chỉ để xem định dạng, KHÔNG sao chép):** `data/sample/applications_sample.csv`.

### 1.2. Đầu ra (Output)
- **File dữ liệu thô bắt buộc:** `data/raw/applications.csv` (UTF-8, phân cách bằng dấu phẩy `,`, giữ nguyên chính xác 18 tên cột của template).
- **Sản phẩm phân tích đi kèm:** Notebook EDA và trả lời các câu hỏi nghiên cứu **RQ1, RQ2, RQ3** (và phần bối cảnh dự án cho **RQ7**) trong `notebooks/`.
- **Kênh bàn giao:** Tạo Pull Request từ nhánh `feature/m2-applications` vào `develop`, điền đầy đủ `.github/pull_request_template.md`.

### 1.3. Trách nhiệm (Responsibilities)
1. Xác nhận và đóng góp ý kiến chốt phạm vi nghiên cứu trong `docs/research_scope.md` (đang `PENDING_APPROVAL`).
2. Thu thập dữ liệu các dự án / sáng kiến triển khai drone dân sự trong giao thông và logistics giai đoạn `2015–2026` từ các nguồn tin cậy (World Bank, thông cáo chính thức của doanh nghiệp vận hành như Zipline/Wing, cơ quan hàng không, bài báo khoa học bình duyệt).
3. Chuẩn hóa phân loại theo 4 nhóm ứng dụng và xác minh trạng thái dự án tại thời điểm truy cập.
4. Thực hiện kiểm định chất lượng dữ liệu cục bộ bằng pipeline ETL của M1 và xử lý toàn bộ bản ghi bị từ chối trước khi mở PR.
5. Xây dựng notebook phân tích xu hướng theo thời gian (RQ1), cơ cấu nhóm ứng dụng (RQ2) và phân bố địa lý (RQ3) sau khi `data/processed/applications.csv` được tạo.

### 1.4. Quy tắc bắt buộc (Rules)
1. **Đơn vị phân tích:** **1 dòng = 1 dự án / chương trình triển khai độc lập**. Không gộp nhiều dự án vào 1 dòng và không tách từng chuyến bay lẻ thành nhiều dòng dự án.
2. **Khóa chính (`project_id`):** Chuỗi không rỗng, duy nhất, không chứa khoảng trắng đầu/cuối (ví dụ: `APP-0001`). **Cấm** dùng tiền tố `SYNTH-` (pipeline ở chế độ production sẽ tự động từ chối).
3. **Loại ứng dụng (`application_type`):** Chỉ nhận 1 trong 4 giá trị chữ thường:
   - `cargo` (vận chuyển hàng hóa & giao hàng)
   - `traffic` (giám sát giao thông)
   - `surveying` (khảo sát & giám sát hạ tầng giao thông)
   - `rescue` (ứng cứu khẩn cấp & cứu hộ liên quan giao thông)
4. **Trạng thái dự án (`project_status`):** Chỉ nhận 1 trong 6 giá trị chữ thường:
   - `announced`, `pilot`, `active`, `completed`, `cancelled`, `unknown`
5. **Năm và ý nghĩa năm (`year`, `year_type`):**
   - `year`: Số nguyên trong `[2015, 2026]`.
   - `year_type`: Chỉ nhận `launch_year`, `announcement_year`, `pilot_start_year`, `report_year`, `completion_year`, `unknown`.
6. **Mã quốc gia ISO-2 (`country`, `country_code`, `region`):**
   - `country` bắt buộc dùng tên tiếng Anh chuẩn (ví dụ: `Vietnam`, `United States`).
   - `country_code` tuân theo chuẩn **ISO 3166-1 alpha-2** gồm đúng 2 chữ cái in hoa (regex `^[A-Z]{2}$`, ví dụ: `VN`, `US`, `AU`, `RW`). Pipeline có bảng ánh xạ `COUNTRY_METADATA` hỗ trợ tự điền `country_code` và `region` cho các quốc gia phổ biến, nhưng M2 cần điền trực tiếp để tránh thiếu sót với quốc gia ngoài bảng ánh xạ.
7. **Quy tắc cặp tọa độ (`latitude`, `longitude`):**
   - `latitude` trong `[-90.0, 90.0]`, `longitude` trong `[-180.0, 180.0]` (hệ tọa độ WGS84, độ thập phân).
   - **Bắt buộc đi theo cặp:** Hoặc cung cấp cả `latitude` và `longitude`, hoặc **để trống cả hai** (`""`). Nếu chỉ có một trong hai trường, validator sẽ từ chối bản ghi (`Incomplete coordinates`).
8. **Truy xuất nguồn gốc bắt buộc (Mandatory Provenance):**
   - Mọi dòng bắt buộc phải có `source_name`, `source_url` (`http://` hoặc `https://`), `source_type` (thuộc `government_agency`, `international_organization`, `peer_reviewed_paper`, `manufacturer_doc`, `company_report`, `market_report`, `reputable_media` — **tuyệt đối không dùng** `synthetic_test`), và `accessed_at` (`YYYY-MM-DD`).
9. **Xử lý giá trị thiếu & dữ liệu mẫu:** Để trống `""` nếu không có thông tin; không điền `"N/A"`, `"Unknown"` vào trường số hay bịa đặt dữ liệu; không sao chép dòng từ `data/sample/`.

### 1.5. Kiểm định chất lượng & Tiêu chí nghiệm thu (Validation & Acceptance Criteria)
- **Lệnh kiểm tra QA cục bộ bắt buộc trước khi tạo PR:**
  ```bash
  python -m src.pipeline --input-dir data/raw --output-dir data/processed
  ```
  *(Lưu ý: Nếu M3/M4 chưa nộp file, có thể kiểm tra riêng tập Applications bằng `python -m src.pipeline --datasets applications --input-dir data/raw --output-dir data/processed`.)*
- **Tiêu chí nghiệm thu:**
  - [ ] File `data/raw/applications.csv` khớp đúng 18 cột của `data/templates/applications_template.csv` và mã hóa UTF-8.
  - [ ] Báo cáo `reports/quality/applications_quality_report.md` đạt `0` bản ghi trùng khóa chính (`project_id`) và `schema_valid = True`.
  - [ ] Toàn bộ bản ghi lỗi trong `data/interim/rejected_applications.csv` (nếu có) đã được rà soát và xử lý dứt điểm (`rejected_records = 0` hoặc có giải trình rõ ràng với M1).
  - [ ] Chạy `python -m pytest -v` pass và mở PR từ `feature/m2-applications` vào `develop` với đầy đủ thông tin trong `.github/pull_request_template.md`.

---

## 2. Bàn giao cho M3 — Drone Performance Data Analyst

### 2.1. Đầu vào (Input)
- **Template chuẩn (0 dòng dữ liệu):** `data/templates/performance_template.csv`
- **Tài liệu hướng dẫn:** `docs/data_dictionary.md` (Mục 2), `docs/data_collection_guide.md` (Mục 4.2), `docs/data_sources.md`, `docs/research_scope.md` (RQ4, RQ5, RQ7), `docs/methodology.md` (Mục 3.3).
- **Dữ liệu tham khảo cấu trúc (KHÔNG sao chép):** `data/sample/performance_sample.csv`.

### 2.2. Đầu ra (Output)
- **File dữ liệu thô bắt buộc:** `data/raw/performance.csv` (UTF-8, phân cách dấu phẩy `,`, đúng 19 cột theo template).
- **Sản phẩm phân tích đi kèm:** Notebook phân tích năng lực vận hành, giới hạn kỹ thuật (RQ4) và so sánh hiệu năng theo nhóm ứng dụng & loại đo lường (RQ5) trong `notebooks/`.
- **Kênh bàn giao:** Tạo Pull Request từ nhánh `feature/m3-performance` vào `develop`.

### 2.3. Trách nhiệm (Responsibilities)
1. Thu thập thông số kỹ thuật từ tài liệu chính thức của nhà sản xuất (datasheet) và dữ liệu đo đạc thực nghiệm / thực địa từ bài báo khoa học bình duyệt hoặc nghiên cứu tình huống (World Bank, cơ quan giao thông/doanh nghiệp vận hành).
2. Phân tách nghiêm ngặt ngữ cảnh đo lường và quy đổi đơn vị vật lý về hệ đơn vị chuẩn.
3. Khai thác thêm chỉ số thay thế (như payload-range capability, tỷ lệ rút ngắn thời gian giao hàng so với đường bộ) nếu `operating_cost` công khai còn khan hiếm (theo `docs/data_sources.md` Mục 4).
4. Chạy pipeline kiểm định cục bộ, xử lý bản ghi bị từ chối và bàn giao file sạch qua PR.

### 2.4. Quy tắc bắt buộc (Rules)
1. **Đơn vị phân tích:** **1 dòng = 1 quan sát hiệu năng của 1 mẫu drone (`drone_model`) trong 1 ngữ cảnh đo cụ thể**. Một mẫu drone có thể có nhiều dòng nếu khác tải trọng, cấu hình pin hoặc phương pháp đo (`measurement_id` duy nhất, ví dụ `PERF-0001`).
2. **Quy tắc tính so sánh được (`measurement_type`):**
   - Bắt buộc gắn 1 trong 3 giá trị:
     - `manufacturer_specification`: Thông số công bố của nhà sản xuất trong điều kiện lý tưởng.
     - `controlled_experiment`: Kết quả thực nghiệm trong môi trường có kiểm soát (lab, bài báo khoa học).
     - `field_observation`: Quan sát vận hành thực địa.
   - **Tuyệt đối không trộn lẫn hoặc tính trung bình gộp** giữa `manufacturer_specification` với `controlled_experiment` hoặc `field_observation`. Khi phân tích hoặc so sánh, bắt buộc phân tầng theo `measurement_type` và mô tả rõ điều kiện đo trong `measurement_context` (tải trọng, pin, gió, địa hình).
3. **Quy tắc đơn vị đo vật lý (`kg`, `km`, `min`):**
   - `payload_kg` tính bằng `kg`, `flight_range_km` tính bằng `km`, `flight_duration_min` và `delivery_time_min` tính bằng `min` (phút). Mọi giá trị phải `>= 0`.
   - Khuyến nghị M3 quy đổi sẵn về `kg`, `km`, `min` trước khi điền và ghi lại giá trị/đơn vị gốc trong `notes`. *(Lưu ý: `src/transformation.py` hỗ trợ tự động quy đổi một số hậu tố như `lb`, `g`, `mi`, `m`, `nm`, `hr`, `s` và ghi chú vào `notes`, nhưng các đơn vị lạ không được hỗ trợ sẽ bị từ chối.)*
   - Giá trị không công bố phải để trống `""` (thành `NaN`), **tuyệt đối không điền `0`**.
4. **Quy tắc chi phí vận hành (`operating_cost`, `currency`, `cost_basis`):**
   - Nếu có giá trị `operating_cost` (`>= 0`), **bắt buộc** phải điền đầy đủ cả `currency` và `cost_basis`. Nếu thiếu một trong hai, bản ghi sẽ bị từ chối.
   - `currency`: Mã ISO 4217 gồm 3 chữ cái in hoa (ví dụ `USD`, `EUR`, `VND`, hoặc `COUNT` theo regex `^([A-Z]{3}|COUNT)$`). **Không tự quy đổi tỷ giá** nếu không ghi rõ tỷ giá và ngày quy đổi trong `notes`.
   - `cost_basis`: Chỉ nhận `per_flight`, `per_delivery`, `per_km`, `per_hour`, `per_kg_km`, `annual`, `other`.
5. **Phạm vi phân loại & thời gian:** `application_type` thuộc `cargo`, `traffic`, `surveying`, `rescue`; `measurement_year` trong `[2015, 2026]`.
6. **Truy xuất nguồn gốc bắt buộc:** Đầy đủ `source_name`, `source_url`, `source_type` (không dùng `synthetic_test`), `accessed_at` (`YYYY-MM-DD`).

### 2.5. Kiểm định chất lượng & Tiêu chí nghiệm thu (Validation & Acceptance Criteria)
- **Lệnh kiểm tra QA cục bộ:**
  ```bash
  python -m src.pipeline --input-dir data/raw --output-dir data/processed
  ```
  *(Hoặc `--datasets performance` khi chạy kiểm tra riêng tập Performance.)*
- **Tiêu chí nghiệm thu:**
  - [ ] `data/raw/performance.csv` đúng 19 cột theo `data/templates/performance_template.csv`, UTF-8.
  - [ ] Không có đơn vị đo sai chuẩn bị từ chối; toàn bộ bản ghi `operating_cost` đều có đủ `currency` và `cost_basis`.
  - [ ] `reports/quality/performance_quality_report.md` đạt `schema_valid = True`, `0` trùng lặp `measurement_id`, `data/interim/rejected_performance.csv` không còn bản ghi lỗi tồn đọng.
  - [ ] `python -m pytest -v` pass và mở PR từ `feature/m3-performance` vào `develop`.

---

## 3. Bàn giao cho M4 — Market Research Analyst

### 3.1. Đầu vào (Input)
- **Template chuẩn (0 dòng dữ liệu):** `data/templates/market_template.csv`
- **Tài liệu hướng dẫn:** `docs/data_dictionary.md` (Mục 3), `docs/data_collection_guide.md` (Mục 4.3), `docs/data_sources.md`, `docs/research_scope.md` (RQ6, RQ7), `docs/methodology.md` (Mục 3.4).
- **Dữ liệu tham khảo cấu trúc (KHÔNG sao chép):** `data/sample/market_sample.csv`.

### 3.2. Đầu ra (Output)
- **File dữ liệu thô bắt buộc:** `data/raw/market.csv` (UTF-8, phân cách dấu phẩy `,`, đúng 19 cột theo template).
- **Sản phẩm phân tích đi kèm:** Notebook phân tích diễn biến thị trường lịch sử và triển vọng dự báo (RQ6) + bối cảnh thị trường/pháp lý Việt Nam (RQ7) trong `notebooks/`.
- **Kênh bàn giao:** Tạo Pull Request từ nhánh `feature/m4-market` vào `develop`.

### 3.3. Trách nhiệm (Responsibilities)
1. Thu thập số liệu thị trường drone liên quan giao thông & logistics (số lượng đội bay đăng ký từ FAA/cơ quan hàng không, quy mô thị trường, doanh thu, tốc độ tăng trưởng công khai từ báo cáo uy tín).
2. Tách biệt rạch ròi số liệu lịch sử thực tế và số liệu dự báo, đồng thời chuẩn hóa nhất quán tên phân khúc thị trường.
3. Đánh giá mức độ đầy đủ dữ liệu cho **Cổng kiểm định mô hình hóa có điều kiện ở Bước 5 (Step 5 conditional modeling gate)**.
4. Kiểm định dữ liệu bằng pipeline ETL, rà soát các file tách riêng `data/interim/market_historical.csv` & `data/interim/market_forecast.csv`, và mở PR vào `develop`.

### 3.4. Quy tắc bắt buộc (Rules)
1. **Đơn vị phân tích:** **1 dòng = 1 quan sát thị trường theo năm (`year` trong `[2015, 2035]`), quốc gia/khu vực (`country_or_region`), và phân khúc (`market_segment`)**. Khóa chính `market_record_id` duy nhất (ví dụ `MKT-0001`).
2. **Quy tắc tách biệt Lịch sử vs Dự báo (`is_forecast`, `forecast_base_year`):**
   - `is_forecast` bắt buộc là `true` (dự báo) hoặc `false` (lịch sử/thực tế).
   - Khi `is_forecast = true`: **bắt buộc** điền `forecast_base_year` (năm gốc lập dự báo, trong `[2015, 2026]`) và phải thỏa mãn `forecast_base_year <= year`.
   - Khi `is_forecast = false`: **bắt buộc để trống** `forecast_base_year` (nếu điền sẽ bị validator từ chối).
3. **Tính nhất quán của `market_segment`:**
   - Sử dụng chuỗi chữ thường dạng `snake_case` nhất quán giữa các năm và nguồn (ví dụ: `drone_logistics`, `cargo_delivery_drones`, `commercial_uas`, `infrastructure_inspection_drones`). Nếu hai báo cáo dùng định nghĩa phân khúc khác nhau, phải giữ tên phân khúc rõ ràng và ghi chú phạm vi định nghĩa gốc trong `notes`, không gộp số liệu lệch định nghĩa.
4. **Quy tắc tiền tệ & đơn vị giá trị (`currency`, `value_unit`):**
   - Nếu điền `market_size` (`>= 0`) hoặc `revenue` (`>= 0`), **bắt buộc** phải điền cả `currency` và `value_unit`.
   - `currency`: Mã ISO 4217 (`USD`, `EUR`, `VND`, ...) hoặc `COUNT` khi đo số lượng thiết bị/đội bay. Không tự quy đổi tiền tệ nếu không có tài liệu tỷ giá rõ ràng.
   - `value_unit`: Chỉ nhận `unit`, `thousand`, `million`, `billion`, `trillion`, `count`, `thousands_of_units`.
5. **Quy tắc tốc độ tăng trưởng (`growth_rate`, `growth_type`, `growth_period_start`, `growth_period_end`):**
   - `growth_rate` (% trong `[-100.0, 500.0]`): nếu có giá trị thì **bắt buộc** điền `growth_type` (`yoy` hoặc `cagr`).
   - Nếu `growth_type = cagr`: **bắt buộc** điền cả `growth_period_start` (`[2010, 2035]`) và `growth_period_end` (`[2015, 2040]`), và bắt buộc thỏa mãn `growth_period_start < growth_period_end`.
6. **Lưu ý Cổng kiểm định mô hình hóa có điều kiện ở Bước 5 (Step 5 Conditional Modeling Gate):**
   - Việc xây dựng mô hình dự báo hoặc hồi quy ở **Bước 5** là **có điều kiện (conditional)**, phụ thuộc hoàn toàn vào cỡ mẫu thực tế, độ dài chuỗi thời gian lịch sử, và tính đồng nhất về định nghĩa phân khúc/tiền tệ của dữ liệu M4 (cùng M2/M3) thu thập được.
   - Nếu dữ liệu công khai bị giới hạn bởi paywall hoặc không đủ dài/đồng nhất để mô hình hóa đáng tin cậy, **tuyệt đối không ép chạy mô hình suy diễn thiếu cơ sở**; thay vào đó, sử dụng phân tích xu hướng mô tả (tách riêng lịch sử/dự báo), các chỉ số thay thế (như số drone đăng ký của FAA, tần suất dự án) và ghi nhận rõ giới hạn nghiên cứu.
7. **Truy xuất nguồn gốc bắt buộc:** Đầy đủ `source_name`, `source_url` (chỉ trích xuất số liệu từ phần công khai đã kiểm chứng, không dùng số liệu không rõ nguồn gốc), `source_type` (không dùng `synthetic_test`), `accessed_at` (`YYYY-MM-DD`).

### 3.5. Kiểm định chất lượng & Tiêu chí nghiệm thu (Validation & Acceptance Criteria)
- **Lệnh kiểm tra QA cục bộ:**
  ```bash
  python -m src.pipeline --input-dir data/raw --output-dir data/processed
  ```
  *(Hoặc `--datasets market` khi kiểm tra riêng tập Market.)*
- **Tiêu chí nghiệm thu:**
  - [ ] `data/raw/market.csv` đúng 19 cột theo `data/templates/market_template.csv`, UTF-8.
  - [ ] Tất cả bản ghi dự báo có `is_forecast = true` và `forecast_base_year <= year`; các bản ghi lịch sử để trống `forecast_base_year`.
  - [ ] Toàn bộ bản ghi `cagr` có `growth_period_start < growth_period_end`; bản ghi có `market_size`/`revenue` đều có đủ `currency` và `value_unit`.
  - [ ] `reports/quality/market_quality_report.md` đạt `schema_valid = True`, `0` trùng lặp `market_record_id`, kiểm tra đối chiếu `data/interim/market_historical.csv` và `data/interim/market_forecast.csv`.
  - [ ] `python -m pytest -v` pass và mở PR từ `feature/m4-market` vào `develop`.

---

## 4. Bàn giao cho M5 — Streamlit Dashboard Developer

### 4.1. Đầu vào (Input)
- **Hợp đồng dữ liệu đầu ra chuẩn hóa (Production Processed Contracts):**
  - `data/processed/applications.csv` (hoặc `.parquet` khi bật `--parquet`)
  - `data/processed/performance.csv`
  - `data/processed/market.csv`
  - *(Tùy chọn hỗ trợ từ pipeline)* `data/interim/market_historical.csv`, `data/interim/market_forecast.csv`, và báo cáo chất lượng tại `reports/quality/*.json`.
- **Dữ liệu mẫu tổng hợp phục vụ dựng giao diện (UI Prototyping ONLY):**
  - `data/sample/applications_sample.csv`, `data/sample/performance_sample.csv`, `data/sample/market_sample.csv`
  - Hoặc đầu ra sau khi chạy `python -m src.pipeline --sample` tại `data/interim/sample_processed/*.csv`.

### 4.2. Đầu ra (Output)
- Ứng dụng Streamlit hoàn chỉnh (file entrypoint ở thư mục gốc, ví dụ `app.py`, và các trang phân tích trong `pages/`), trực quan hóa tương tác bằng Plotly (`plotly>=5.20.0`).
- **Kênh bàn giao:** Pull Request từ nhánh `feature/m5-dashboard` vào `develop`.

### 4.3. Hợp đồng cấu trúc dữ liệu (Processed Dataset Contracts — khớp `src/schemas.py`)

M5 thiết kế toàn bộ hàm đọc dữ liệu và biểu đồ dựa đúng trên tên cột và kiểu dữ liệu được kiểm định bởi Pandera trong `src/schemas.py`:

#### A. `data/processed/applications.csv` (18 cột)
| Tên cột | Kiểu dữ liệu (`src/schemas.py`) | Cho phép Null | Ràng buộc chính |
|---|---|---|---|
| `project_id` | `str` | Không | Duy nhất, độ dài >= 1 |
| `project_name` | `str` | Không | Độ dài >= 2 |
| `application_type` | `str` | Không | `cargo`, `traffic`, `surveying`, `rescue` |
| `country` | `str` | Không | Độ dài >= 2 |
| `country_code` | `str` | Có | Regex `^[A-Z]{2}$` |
| `region` | `str` | Có | Tên khu vực chuẩn |
| `location` | `str` | Có | Địa điểm cụ thể |
| `latitude` | `float` | Có | `[-90.0, 90.0]` (đi cặp với `longitude`) |
| `longitude` | `float` | Có | `[-180.0, 180.0]` (đi cặp với `latitude`) |
| `year` | `Int64` | Không | `[2015, 2026]` |
| `year_type` | `str` | Không | `launch_year`, `announcement_year`, `pilot_start_year`, `report_year`, `completion_year`, `unknown` |
| `organization` | `str` | Không | Độ dài >= 1 |
| `project_status` | `str` | Không | `announced`, `pilot`, `active`, `completed`, `cancelled`, `unknown` |
| `source_name` | `str` | Không | Độ dài >= 1 |
| `source_url` | `str` | Không | Regex URL `http(s)://...` |
| `source_type` | `str` | Không | Danh mục `SOURCE_TYPES` |
| `accessed_at` | `str` | Không | `YYYY-MM-DD` |
| `notes` | `str` | Có | Ghi chú tự do |

#### B. `data/processed/performance.csv` (19 cột)
| Tên cột | Kiểu dữ liệu (`src/schemas.py`) | Cho phép Null | Ràng buộc chính |
|---|---|---|---|
| `measurement_id` | `str` | Không | Duy nhất, độ dài >= 1 |
| `drone_model` | `str` | Không | Độ dài >= 1 |
| `manufacturer` | `str` | Không | Độ dài >= 1 |
| `application_type` | `str` | Không | `cargo`, `traffic`, `surveying`, `rescue` |
| `payload_kg` | `float` | Có | `>= 0.0` (đơn vị `kg`) |
| `flight_range_km` | `float` | Có | `>= 0.0` (đơn vị `km`) |
| `flight_duration_min` | `float` | Có | `>= 0.0` (đơn vị `min`) |
| `delivery_time_min` | `float` | Có | `>= 0.0` (đơn vị `min`) |
| `operating_cost` | `float` | Có | `>= 0.0` (nếu có thì có `currency` & `cost_basis`) |
| `currency` | `str` | Có | Regex `^([A-Z]{3}\|COUNT)$` |
| `cost_basis` | `str` | Có | `per_flight`, `per_delivery`, `per_km`, `per_hour`, `per_kg_km`, `annual`, `other` |
| `measurement_type` | `str` | Không | `manufacturer_specification`, `controlled_experiment`, `field_observation` |
| `measurement_context` | `str` | Có | Mô tả điều kiện đo |
| `measurement_year` | `Int64` | Không | `[2015, 2026]` |
| `source_name` | `str` | Không | Độ dài >= 1 |
| `source_url` | `str` | Không | Regex URL `http(s)://...` |
| `source_type` | `str` | Không | Danh mục `SOURCE_TYPES` |
| `accessed_at` | `str` | Không | `YYYY-MM-DD` |
| `notes` | `str` | Có | Ghi chú quy đổi / giới hạn |

#### C. `data/processed/market.csv` (19 cột)
| Tên cột | Kiểu dữ liệu (`src/schemas.py`) | Cho phép Null | Ràng buộc chính |
|---|---|---|---|
| `market_record_id` | `str` | Không | Duy nhất, độ dài >= 1 |
| `year` | `Int64` | Không | `[2015, 2035]` |
| `country_or_region` | `str` | Không | Độ dài >= 2 |
| `market_segment` | `str` | Không | Độ dài >= 2 |
| `market_size` | `float` | Có | `>= 0.0` |
| `revenue` | `float` | Có | `>= 0.0` |
| `currency` | `str` | Có | Regex `^([A-Z]{3}\|COUNT)$` |
| `value_unit` | `str` | Có | `unit`, `thousand`, `million`, `billion`, `trillion`, `count`, `thousands_of_units` |
| `growth_rate` | `float` | Có | `[-100.0, 500.0]` (`%`) |
| `growth_type` | `str` | Có | `yoy`, `cagr` |
| `growth_period_start` | `Int64` | Có | `[2010, 2035]` (`< growth_period_end`) |
| `growth_period_end` | `Int64` | Có | `[2015, 2040]` (`> growth_period_start`) |
| `is_forecast` | `bool` | Không | `True` (dự báo) hoặc `False` (lịch sử) |
| `forecast_base_year` | `Int64` | Có | `[2015, 2026]` (bắt buộc khi `is_forecast = True`) |
| `source_name` | `str` | Không | Độ dài >= 1 |
| `source_url` | `str` | Không | Regex URL `http(s)://...` |
| `source_type` | `str` | Không | Danh mục `SOURCE_TYPES` |
| `accessed_at` | `str` | Không | `YYYY-MM-DD` |
| `notes` | `str` | Có | Ghi chú phương pháp / định nghĩa |

### 4.4. Hướng dẫn tích hợp & Quy tắc hiển thị Dashboard (Integration Rules)
1. **Kiến trúc đa trang trong `pages/`:** Tổ chức rõ ràng theo 3 tập dữ liệu và tổng quan nghiên cứu (ví dụ: Tổng quan & Chất lượng dữ liệu, Phân tích Ứng dụng, Phân tích Hiệu năng, Phân tích Thị trường, Góc nhìn Việt Nam & Hạn chế nghiên cứu).
2. **Tách biệt biểu đồ thị trường Lịch sử vs Dự báo:**
   - Khi vẽ chuỗi thời gian từ `market.csv`, **bắt buộc** tách riêng `is_forecast == False` (lịch sử — nét liền) và `is_forecast == True` (dự báo — nét đứt/màu riêng kèm đường mốc hoặc chú thích `forecast_base_year`).
   - Luôn lọc hoặc chuẩn hóa theo cùng `market_segment`, `country_or_region`, `currency` và `value_unit` trước khi vẽ/cộng tổng; tuyệt đối không cộng gộp `USD` với `EUR`/`COUNT` hoặc `million` với `billion`.
3. **Phân tầng hiệu năng theo `measurement_type`:**
   - Mọi biểu đồ so sánh `payload_kg`, `flight_range_km`, `flight_duration_min`, `delivery_time_min`, `operating_cost` **bắt buộc** phân tầng (màu sắc, subplot hoặc bộ lọc mặc định) theo `measurement_type` (`manufacturer_specification`, `controlled_experiment`, `field_observation`). Không hiển thị giá trị trung bình gộp chung cả 3 loại.
   - Với `operating_cost`, phải lọc/nhóm theo cùng `currency` và `cost_basis`.
4. **Xử lý giá trị thiếu là `NaN`:**
   - Đọc CSV giữ nguyên `NaN` / `pd.NA` (dùng `dtype={"year": "Int64", ...}` hoặc ép kiểu nullable tương ứng).
   - **Tuyệt đối không** dùng `.fillna(0)` cho các chỉ số định lượng (`payload_kg`, `operating_cost`, `market_size`, `revenue`, v.v.). Hiển thị rõ số lượng quan sát hợp lệ (`n`) và tỷ lệ thiếu trên từng thẻ KPI / biểu đồ.
   - Với bản đồ địa lý của `applications.csv`, chỉ vẽ các dòng có đủ cả `latitude` và `longitude` không phải `NaN`, đồng thời ghi chú số dự án bị ẩn khỏi bản đồ do chỉ có dữ liệu cấp quốc gia/thành phố.
5. **Quy tắc dùng dữ liệu mẫu tổng hợp để dựng giao diện (UI Prototyping):**
   - Khi `data/processed/*.csv` chưa có dữ liệu thật, M5 sử dụng `data/sample/*_sample.csv` hoặc chạy `python -m src.pipeline --sample` (đầu ra nằm ở `data/interim/sample_processed/`, **không bao giờ** ghi vào `data/processed/`).
   - Khi dashboard đang chạy với dữ liệu mẫu (nhận diện qua chế độ cấu hình, đường dẫn `data/sample` / `sample_processed`, `source_type == "synthetic_test"` hoặc mã `SYNTH-*`), **bắt buộc** hiển thị banner cảnh báo nổi bật ở đầu mọi trang (ví dụ `st.warning` / `st.error` không thể tắt): *"CẢNH BÁO: Đang hiển thị DỮ LIỆU MẪU TỔNG HỢP (SYNTHETIC TEST DATA) chỉ dùng cho kiểm thử giao diện — không phải kết quả nghiên cứu thật."*
   - **Tuyệt đối không** chụp màn hình hoặc trình bày số liệu từ `data/sample/` như kết quả nghiên cứu trong báo cáo cuối kỳ.

### 4.5. Tiêu chí nghiệm thu (Acceptance Criteria)
- [ ] Giao diện chạy ổn định với cả bộ dữ liệu mẫu (`--sample` / `data/sample/`) và sẵn sàng nhận trực tiếp `data/processed/*.csv` ngay khi M2–M4 hoàn tất mà không cần sửa schema.
- [ ] Có banner cảnh báo rõ ràng khi phát hiện dữ liệu `SYNTHETIC` / `synthetic_test`; không hiển thị cảnh báo sai khi nạp dữ liệu thật hợp lệ.
- [ ] Biểu đồ thị trường tách biệt rạch ròi `is_forecast == False` và `is_forecast == True`; biểu đồ hiệu năng phân tầng theo `measurement_type`.
- [ ] Xử lý an toàn giá trị `NaN` (không biến `NaN` thành `0`), hiển thị đầy đủ nguồn trích dẫn (`source_name`, `source_url`) khi xem chi tiết.
- [ ] `python -m pytest -v` và `ruff check src tests` pass; mở PR từ `feature/m5-dashboard` vào `develop`.
