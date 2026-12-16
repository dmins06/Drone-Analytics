# Phương Pháp Luận Nghiên Cứu & Kiến Trúc Dữ Liệu (Methodology)

> **Dự án:** P05 — Drone Analytics  
> **Phụ trách tài liệu:** M1 — Data Engineer  
> **Cập nhật:** 2026-12-16

---

## 1. Tổng quan phương pháp tiếp cận

Dự án áp dụng quy trình khoa học dữ liệu có kiểm chứng nguồn gốc (provenance-first) theo **vòng đời Khoa học Dữ liệu 7 bước** và tách biệt rõ ba tầng dữ liệu:
1. **Dữ liệu ứng dụng triển khai (`applications` — M2):** Đơn vị phân tích là *Dự án / Sáng kiến triển khai*.
2. **Dữ liệu hiệu năng drone (`performance` — M3):** Đơn vị phân tích là *Quan sát hiệu năng theo mẫu drone và ngữ cảnh đo*.
3. **Dữ liệu thị trường (`market` — M4):** Đơn vị phân tích là *Quan sát thị trường theo phân khúc, khu vực và năm*.

Ba bộ dữ liệu được thiết kế **độc lập về mặt lược đồ** nhằm tránh sai lệch đơn vị phân tích (ví dụ: một dự án có thể dùng nhiều mẫu drone, một mẫu drone có nhiều thông số theo ngữ cảnh đo, còn dữ liệu thị trường là chỉ số tổng hợp cấp vĩ mô).

---

## 2. Vòng đời Khoa học Dữ liệu 7 bước (7-Step Data Science Lifecycle)

Toàn bộ quá trình thực hiện nghiên cứu được tổ chức theo 7 bước tuần tự, gắn rõ vai trò của từng thành viên (`M1`–`M5`) và các mã nhiệm vụ nền tảng đã xác định (`T01`, `T02`, `T09`, `T15`, `T16`, `T17` của M1; phần việc của M2–M5 được mô tả theo đúng vai trò phụ trách):

| Bước | Tên bước trong vòng đời | Mã nhiệm vụ & Thành viên phụ trách | Đầu vào & Hoạt động cốt lõi | Đầu ra bắt buộc |
|---|---|---|---|---|
| **Bước 1** | **Xác định phạm vi nghiên cứu** *(Research Scope Definition)* | **`T01`** — M1 đề xuất; **M1–M5** thảo luận và phê duyệt | Xác định bối cảnh vấn đề, giai đoạn `2015–2026`, phạm vi địa lý (Toàn cầu + VN/SEA), tiêu chí chọn lọc/loại trừ, 4 nhóm ứng dụng, RQ1–RQ7, 6 đơn vị phân tích và cổng kiểm định Bước 5. | [docs/research_scope.md](research_scope.md) được cả 5 thành viên ký xác nhận. |
| **Bước 2** | **Thu thập dữ liệu** *(Data Collection)* | **`T02`** — M1 thiết kế Data Dictionary, template CSV, hướng dẫn & đánh giá nguồn khả thi; **M2, M3, M4** trực tiếp thu thập dữ liệu thật | Sử dụng đúng template tại `data/templates/` để thu thập dữ liệu thật có kiểm chứng nguồn vào `data/raw/` (`M2`: `applications.csv`; `M3`: `performance.csv`; `M4`: `market.csv`). Tuân thủ nghiêm ngặt quy tắc nguồn gốc và chống bịa đặt số liệu. | `data/raw/applications.csv`, `data/raw/performance.csv`, `data/raw/market.csv` kèm metadata nguồn đầy đủ. |
| **Bước 3** | **Làm sạch & kiểm định dữ liệu** *(Data Cleaning & Validation)* | **`T09`** + QA tự động — **M1** xây dựng và vận hành pipeline | Chạy pipeline ETL (`src/ingestion.py`, `src/cleaning.py`, `src/transformation.py`, `src/validation.py`, `src/quality_report.py`) để chuẩn hóa định dạng, phát hiện trùng lặp, kiểm định Pandera schemas và quy tắc QA. Tách bản ghi lỗi để M2/M3/M4 rà soát lại ở nguồn. | `data/processed/*.csv` sạch; `data/interim/rejected_*.csv`; báo cáo QA tại `reports/quality/*.json & .md`. |
| **Bước 4** | **Phân tích khám phá dữ liệu** *(Exploratory Data Analysis — EDA)* | **M2, M3, M4** thực hiện theo từng nhánh nghiên cứu trong `notebooks/` | Thống kê mô tả, phân bố theo thời gian/khu vực/nhóm ứng dụng (**M2**: RQ1–RQ3); phân tầng hiệu năng theo `measurement_type` & nhóm ứng dụng (**M3**: RQ4–RQ5); phân tích tăng trưởng thị trường tách biệt lịch sử/dự báo & bối cảnh Việt Nam/Đông Nam Á (**M4**: RQ6–RQ7). | Notebooks EDA sạch, tái lập được, chỉ dùng dữ liệu từ `data/processed/`. |
| **Bước 5** | **Mô hình hóa dự báo** *(Predictive Modeling — Có điều kiện)* | **Toàn nhóm đánh giá** theo Cổng kiểm định khả thi (*Conditional Feasibility Gate*) | **Chỉ thực hiện khi dữ liệu thật sau Bước 3 đáp ứng đầy đủ các tiêu chí thống kê & chất lượng** (cỡ mẫu tối thiểu, tỷ lệ thiếu `<= 20%`, đồng nhất đơn vị/ngữ cảnh, không trộn `is_forecast = True`, không rò rỉ dữ liệu) theo mục 6 của `docs/research_scope.md`. Nếu không đạt, ghi nhận `SKIPPED / NOT FEASIBLE`. | Mô hình giải thích được kèm kiểm định sai số (nếu đạt Gate), hoặc biên bản lý do bỏ qua minh bạch (nếu không đạt Gate). |
| **Bước 6** | **Trực quan hóa dữ liệu** *(Data Visualization)* | **`T15`** (M1 kiểm định chất lượng đầu ra & tính nhất quán số liệu) + **M5** phát triển Streamlit Dashboard | Thiết kế các trang trực quan hóa tương tác trong `pages/` và ứng dụng Streamlit chính dựa trên `data/processed/` thật; hiển thị rõ chú thích đơn vị phân tích, tách biệt số liệu lịch sử và dự báo, phân tầng `measurement_type`, và gắn cảnh báo nếu đang xem dữ liệu mẫu (`SYNTHETIC`). | Các trang Dashboard hoàn chỉnh trong `pages/`, vượt qua kiểm tra QA số liệu từ M1 (`T15`). |
| **Bước 7** | **Báo cáo nghiên cứu** *(Research Report)* | **`T16`** (M1 điều phối tổng hợp báo cáo) + **`T17`** (M1 hoàn thiện GitHub repository & hỗ trợ demo) cùng **toàn nhóm M1–M5** | Tổng hợp phát hiện nghiên cứu trả lời trực tiếp RQ1–RQ7, trình bày hạn chế dữ liệu/khoảng trống bằng chứng tại Việt Nam, hoàn tất kiểm thử CI, đóng gói repository và diễn tập demo cuối kỳ. | Báo cáo nghiên cứu cuối kỳ, slide/demo hoàn chỉnh, repository ổn định trên `main`. |

---

## 3. Phân biệt Sẵn sàng hạ tầng vs Hoàn thành nghiên cứu thực tế

> **NGUYÊN TẮC QUẢN TRỊ TIẾN ĐỘ BẮT BUỘC:** Tuyệt đối **không đánh đồng** việc hoàn thành mã nguồn kỹ thuật với việc hoàn thành bước nghiên cứu tương ứng trên dữ liệu thật.

| Trạng thái | Định nghĩa | Ví dụ cụ thể trong dự án | Ý nghĩa đối với tiến độ |
|---|---|---|---|
| **Sẵn sàng hạ tầng** *(Infrastructure Readiness)* | Các công cụ, lược đồ, template CSV, bộ kiểm thử tự động, dữ liệu mẫu `SYNTHETIC` và khung tài liệu đã được xây dựng và kiểm thử chạy đúng về mặt kỹ thuật. | - Có `data/templates/*.csv` và `docs/data_dictionary.md`<br>- Có `src/` pipeline và `tests/` pass trên `data/sample/`<br>- Có khung cấu trúc `notebooks/`, `pages/` | Chỉ chứng minh **nền tảng kỹ thuật đã sẵn sàng tiếp nhận dữ liệu**. **Không** được phép đánh dấu Bước 2, 3, 4, 5, 6 hay 7 là đã hoàn thành nghiên cứu. |
| **Hoàn thành nghiên cứu thực tế** *(Actual Research Completion)* | Dữ liệu thật có nguồn gốc kiểm chứng đã được thu thập vào `data/raw/`, đi qua pipeline ra `data/processed/` đạt chuẩn QA, được phân tích EDA/trực quan hóa/tổng hợp thành bằng chứng trả lời RQ1–RQ7 và được nhóm nghiệm thu. | - Bước 2 xong khi có `data/raw/*.csv` thật đủ nguồn.<br>- Bước 3 xong khi `data/processed/*.csv` thật vượt qua QA.<br>- Bước 4/6/7 xong khi biểu đồ, notebook và báo cáo dùng **dữ liệu thật** hoàn chỉnh. | Là căn cứ duy nhất để đánh dấu hoàn thành từng bước trong vòng đời Khoa học Dữ liệu và báo cáo kết quả học thuật. |

---

## 4. Quy trình kỹ thuật dữ liệu (Data Engineering Pipeline)

```mermaid
flowchart LR
    A[Nguồn dữ liệu tin cậy] --> B[Thu thập theo Template CSV<br/>M2 / M3 / M4]
    B --> C[data/raw/*.csv<br/>Giữ nguyên bản gốc]
    C --> D[Extract & Ingestion<br/>Kiểm tra file, UTF-8, cột]
    D --> E[Cleaning & Transformation<br/>Chuẩn hóa, phát hiện trùng lặp]
    E --> F[Validation - Pandera & QA Rules<br/>Tách bản ghi lỗi]
    F -->|Hợp lệ| G[data/processed/*.csv<br/>& optional Parquet]
    F -->|Không hợp lệ| H[data/interim/rejected_*.csv<br/>Kèm lý do lỗi]
    F --> I[reports/quality/*.json & .md<br/>Báo cáo chất lượng]
    G --> J[Notebooks phân tích M2/M3/M4<br/>& Streamlit Dashboard M5]
```

---

## 5. Các nguyên tắc phương pháp luận bắt buộc

### 5.1. Tính toàn vẹn và nguồn gốc dữ liệu (Data Provenance)
- Mọi bản ghi dữ liệu nghiên cứu thật đều phải có thông tin nguồn (`source_name`, `source_url`, `source_type`, `accessed_at`).
- Tuyệt đối không bịa đặt số liệu, trích dẫn hoặc URL.
- Dữ liệu mẫu kiểm thử (`data/sample/`) được đánh dấu rõ ràng (`SYNTHETIC`) và **không bao giờ** trộn lẫn với dữ liệu nghiên cứu thật (`data/raw/` -> `data/processed/`).

### 5.2. Xử lý giá trị khuyết thiếu và bản ghi lỗi
- **Không tự động thay giá trị số bị thiếu bằng `0`**: Một trường `operating_cost` hoặc `delivery_time_min` bị thiếu mang ý nghĩa *"chưa có thông tin"*, hoàn toàn khác với giá trị bằng `0`.
- **Không âm thầm xóa bản ghi không hợp lệ**: Mọi bản ghi không đạt quy tắc kiểm định được xuất ra file `data/interim/rejected_<dataset>.csv` kèm cột `validation_errors` ghi rõ nguyên nhân để M2/M3/M4 rà soát và sửa ở nguồn.

### 5.3. Tính so sánh được của dữ liệu hiệu năng (M3)
- Phân biệt nghiêm ngặt 3 loại đo lường (`measurement_type`):
  - `manufacturer_specification`: Thông số công bố của nhà sản xuất trong điều kiện lý tưởng.
  - `controlled_experiment`: Kết quả thực nghiệm trong môi trường có kiểm soát (phòng lab, bài báo khoa học).
  - `field_observation`: Quan sát vận hành thực địa.
- Không gộp trung bình chung giữa thông số nhà sản xuất và dữ liệu đo thực địa mà không phân tầng theo `measurement_type`.

### 5.4. Tách biệt số liệu lịch sử và dự báo thị trường (M4)
- Mọi bản ghi thị trường phải gắn cờ `is_forecast` (`True`/`False`).
- Khi `is_forecast = True`, cần ghi rõ `forecast_base_year` (năm gốc dự báo).
- Pipeline tự động gắn nhãn/hỗ trợ tách tập lịch sử và tập dự báo để tránh biểu đồ nối liền số thực tế với số dự báo mà không cảnh báo người xem.
- **Không tự ý quy đổi tiền tệ** nếu không có tỷ giá và ngày quy đổi được ghi nhận rõ ràng; giữ nguyên `currency` gốc từ nguồn.

### 5.5. Nguyên tắc cho Bước 5 — Mô hình hóa dự báo có điều kiện
- Bước 5 không mặc định bắt buộc phải có mô hình học máy phức tạp nếu dữ liệu thực nghiệm không đủ điều kiện thống kê.
- Mọi quyết định triển khai hoặc bỏ qua Bước 5 phải đối chiếu trực tiếp với **4 tiêu chí Cổng kiểm định khả thi** tại [docs/research_scope.md](research_scope.md) (cỡ mẫu tối thiểu, tỷ lệ khuyết thiếu, tính đồng nhất đơn vị/ngữ cảnh, độ phủ nguồn & chống rò rỉ dữ liệu).

---

## 6. Quy chuẩn kiểm định chất lượng dữ liệu

Mỗi lần chạy pipeline, hệ thống tự động tạo báo cáo chất lượng ở cả định dạng JSON và Markdown tại `reports/quality/`:
- Số bản ghi tổng, số bản ghi hợp lệ, số bản ghi bị từ chối.
- Số bản ghi trùng khóa chính (`project_id`, `measurement_id`, `market_record_id`).
- Thống kê giá trị thiếu và tỷ lệ đầy đủ (completeness %) theo từng cột.
- Danh sách lỗi kiểm định (thiếu trường bắt buộc, sai danh mục, năm không hợp lệ, URL không hợp lệ, giá trị vật lý âm, tọa độ ngoài dải `[-90, 90]` / `[-180, 180]`, thiếu đơn vị tiền tệ khi có chi phí/doanh thu, sai kỳ tăng trưởng).
- Mức độ bao phủ nguồn dữ liệu (`source_name`, `source_type`) và dấu thời gian xử lý (UTC ISO-8601).
