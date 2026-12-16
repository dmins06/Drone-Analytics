# Từ Điển Dữ Liệu (Data Dictionary — T02)

> **Dự án:** P05 — Drone Analytics  
> **Phụ trách:** M1 — Data Engineer  
> **Phiên bản lược đồ:** 1.0.0  
> **Lược đồ kiểm định máy đọc (Pandera):** [src/schemas.py](../src/schemas.py)  
> **Nguyên tắc kiến trúc:** Thiết kế **3 tập dữ liệu độc lập** (`applications`, `performance`, `market`), tuyệt đối không ép gộp chung vào một bảng để tránh sai lệch đơn vị phân tích.

---

## Quy ước chung cho cả 3 tập dữ liệu

- **Định dạng file:** CSV, bảng mã UTF-8, phân cách bằng dấu phẩy (`,`).
- **Xử lý giá trị thiếu (Null handling):** Giá trị thiếu biểu diễn bằng chuỗi rỗng `""` trong CSV (đọc thành `NaN` / `None` trong Pandas). **Không bao giờ** thay giá trị số bị thiếu bằng `0` trừ khi có giải thích rõ ràng.
- **Loại nguồn chuẩn (`source_type`):** `government_agency`, `international_organization`, `peer_reviewed_paper`, `manufacturer_doc`, `company_report`, `market_report`, `reputable_media`, `synthetic_test` *(chỉ dùng cho dữ liệu mẫu kiểm thử)*.
- **Định dạng ngày (`accessed_at`):** ISO 8601 `YYYY-MM-DD` (ví dụ: `2026-12-15`).
- **Định dạng URL (`source_url`):** Phải bắt đầu bằng `http://` hoặc `https://` và có tên miền hợp lệ.

---

## 1. Dataset A — Applications (`applications.csv`)

- **Người thu thập:** M2 (Drone Application Data Analyst)
- **Đơn vị phân tích:** 1 dòng = 1 dự án / chương trình triển khai drone trong giao thông & logistics
- **Template:** [applications_template.csv](../data/templates/applications_template.csv)
- **Đầu ra chuẩn hóa:** `data/processed/applications.csv`

| Trường (`column`) | Mô tả | Kiểu dữ liệu | Bắt buộc | Giá trị cho phép | Đơn vị đo | Xử lý Null | Quy tắc kiểm định | Ví dụ định dạng |
|---|---|---|---|---|---|---|---|---|
| `project_id` | Mã định danh duy nhất của dự án | `string` | Bắt buộc | Chuỗi không rỗng, duy nhất | Không | Không cho phép Null | Không trùng lặp khóa chính; không chứa khoảng trắng đầu/cuối | `APP-0001` |
| `project_name` | Tên chính thức hoặc mô tả ngắn của dự án | `string` | Bắt buộc | Chuỗi văn bản không rỗng | Không | Không cho phép Null | Độ dài ≥ 2 ký tự | `Medical Drone Delivery Pilot` |
| `application_type` | Nhóm ứng dụng giao thông & logistics | `string` (category) | Bắt buộc | `cargo`, `traffic`, `surveying`, `rescue` | Không | Không cho phép Null | Chuẩn hóa chữ thường; chỉ nhận 4 giá trị quy định | `cargo` |
| `country` | Tên quốc gia triển khai (tiếng Anh chuẩn) | `string` | Bắt buộc | Tên quốc gia chuẩn (ví dụ: `Vietnam`, `United States`) | Không | Không cho phép Null | Chuẩn hóa theo bảng ánh xạ tên quốc gia | `Vietnam` |
| `country_code` | Mã quốc gia theo chuẩn ISO 3166-1 alpha-2 | `string` | Tùy chọn (khuyến nghị) | 2 chữ cái in hoa (VD: `VN`, `US`, `AU`) | Không | Cho phép Null (pipeline tự suy ra nếu có trong bảng ánh xạ) | Regex `^[A-Z]{2}$` | `VN` |
| `region` | Khu vực địa lý | `string` | Tùy chọn | `North America`, `Europe`, `East Asia`, `Southeast Asia`, `South Asia`, `Oceania`, `Sub-Saharan Africa`, `Middle East and North Africa`, `Latin America and Caribbean`, `Global` | Không | Cho phép Null (pipeline tự suy ra theo `country_code` nếu có) | Chuẩn hóa từ danh mục khu vực | `Southeast Asia` |
| `location` | Thành phố, tỉnh hoặc địa điểm cụ thể | `string` | Tùy chọn | Chuỗi văn bản | Không | Giữ Null nếu nguồn chỉ nêu cấp quốc gia | Chuẩn hóa khoảng trắng | `Ho Chi Minh City` |
| `latitude` | Vĩ độ địa điểm triển khai | `float` | Tùy chọn | Số thực trong `[-90.0, 90.0]` | Độ thập phân (WGS84) | Giữ Null nếu không có tọa độ; phải đi cặp với `longitude` | `-90.0 <= latitude <= 90.0` | `10.8231` |
| `longitude` | Kinh độ địa điểm triển khai | `float` | Tùy chọn | Số thực trong `[-180.0, 180.0]` | Độ thập phân (WGS84) | Giữ Null nếu không có tọa độ; phải đi cặp với `latitude` | `-180.0 <= longitude <= 180.0` | `106.6297` |
| `year` | Năm đại diện của dự án | `int` (Int64) | Bắt buộc | Số nguyên trong `[2015, 2026]` *(phạm vi nghiên cứu)* | Năm dương lịch | Không cho phép Null | `2015 <= year <= 2026` | `2024` |
| `year_type` | Ý nghĩa của cột `year` | `string` | Bắt buộc | `launch_year`, `announcement_year`, `pilot_start_year`, `report_year`, `completion_year`, `unknown` | Không | Không cho phép Null | Chuẩn hóa chữ thường, thuộc danh mục cho phép | `pilot_start_year` |
| `organization` | Tổ chức/doanh nghiệp/cơ quan chủ trì triển khai | `string` | Bắt buộc | Chuỗi văn bản không rỗng | Không | Không cho phép Null | Không để trống | `Example Logistics Corp` |
| `project_status` | Trạng thái hiện tại của dự án | `string` (category) | Bắt buộc | `announced`, `pilot`, `active`, `completed`, `cancelled`, `unknown` | Không | Không cho phép Null | Chuẩn hóa chữ thường, chỉ nhận 6 giá trị quy định | `pilot` |
| `source_name` | Tên nguồn thông tin/tài liệu tham khảo | `string` | Bắt buộc | Chuỗi văn bản không rỗng | Không | Không cho phép Null | Không để trống | `World Bank Report` |
| `source_url` | Đường dẫn trực tiếp tới nguồn tài liệu | `string` | Bắt buộc | URL hợp lệ (`http://` hoặc `https://`) | Không | Không cho phép Null | Khớp biểu thức URL hợp lệ | `https://documents.worldbank.org/...` |
| `source_type` | Phân loại nguồn dữ liệu | `string` (category) | Bắt buộc | Xem mục *Quy ước chung* | Không | Không cho phép Null | Thuộc danh mục `source_type` chuẩn | `international_organization` |
| `accessed_at` | Ngày truy cập và ghi nhận nguồn | `string` (date) | Bắt buộc | Định dạng `YYYY-MM-DD` | Ngày ISO | Không cho phép Null | Ngày hợp lệ, không vượt quá ngày hiện tại | `2026-12-15` |
| `notes` | Ghi chú bổ sung, bối cảnh hoặc giới hạn của bản ghi | `string` | Tùy chọn | Chuỗi văn bản tự do | Không | Giữ Null nếu không có ghi chú | Chuẩn hóa khoảng trắng | `Cross-checked with official press release` |

---

## 2. Dataset B — Performance (`performance.csv`)

- **Người thu thập:** M3 (Drone Performance Data Analyst)
- **Đơn vị phân tích:** 1 dòng = 1 quan sát hiệu năng của 1 mẫu drone trong 1 ngữ cảnh đo cụ thể
- **Template:** [performance_template.csv](../data/templates/performance_template.csv)
- **Đầu ra chuẩn hóa:** `data/processed/performance.csv`
- **Cảnh báo phương pháp:** Tuyệt đối không đánh đồng `manufacturer_specification` với `controlled_experiment` hoặc `field_observation`.

| Trường (`column`) | Mô tả | Kiểu dữ liệu | Bắt buộc | Giá trị cho phép | Đơn vị đo | Xử lý Null | Quy tắc kiểm định | Ví dụ định dạng |
|---|---|---|---|---|---|---|---|---|
| `measurement_id` | Mã định danh duy nhất của bản ghi hiệu năng | `string` | Bắt buộc | Chuỗi không rỗng, duy nhất | Không | Không cho phép Null | Không trùng lặp khóa chính | `PERF-0001` |
| `drone_model` | Tên mẫu thiết bị bay không người lái | `string` | Bắt buộc | Chuỗi không rỗng | Không | Không cho phép Null | Không để trống | `DJI FlyCart 30` |
| `manufacturer` | Nhà sản xuất thiết bị | `string` | Bắt buộc | Chuỗi không rỗng | Không | Không cho phép Null | Không để trống | `DJI` |
| `application_type` | Nhóm ứng dụng gắn với quan sát hiệu năng | `string` (category) | Bắt buộc | `cargo`, `traffic`, `surveying`, `rescue` | Không | Không cho phép Null | Chỉ nhận 4 giá trị chuẩn | `cargo` |
| `payload_kg` | Tải trọng mang theo | `float` | Tùy chọn | Số thực `>= 0` | `kg` | Giữ Null nếu không công bố (không thay bằng 0) | `payload_kg >= 0` | `30.0` |
| `flight_range_km` | Tầm bay tối đa hoặc cự ly bay đo được | `float` | Tùy chọn | Số thực `>= 0` | `km` | Giữ Null nếu không công bố | `flight_range_km >= 0` | `16.0` |
| `flight_duration_min` | Thời lượng bay | `float` | Tùy chọn | Số thực `>= 0` | `min` (phút) | Giữ Null nếu không công bố | `flight_duration_min >= 0` | `18.0` |
| `delivery_time_min` | Thời gian hoàn tất một lượt giao hàng | `float` | Tùy chọn | Số thực `>= 0` | `min` (phút) | Giữ Null nếu không áp dụng/không đo | `delivery_time_min >= 0` | `12.5` |
| `operating_cost` | Chi phí vận hành theo `cost_basis` | `float` | Tùy chọn | Số thực `>= 0` | Theo `currency` & `cost_basis` | Giữ Null nếu không công bố | `operating_cost >= 0`; nếu có giá trị thì **bắt buộc** có `currency` và `cost_basis` | `4.50` |
| `currency` | Mã đơn vị tiền tệ gốc của `operating_cost` | `string` | Bắt buộc nếu có `operating_cost` | Mã ISO 4217 (3 chữ in hoa: `USD`, `EUR`, `VND`, ...) | ISO 4217 | Giữ Null nếu `operating_cost` là Null | Regex `^[A-Z]{3}$`; không tự quy đổi tỷ giá nếu không có tài liệu | `USD` |
| `cost_basis` | Đơn vị tính của chi phí vận hành | `string` | Bắt buộc nếu có `operating_cost` | `per_flight`, `per_delivery`, `per_km`, `per_hour`, `per_kg_km`, `annual`, `other` | Không | Giữ Null nếu `operating_cost` là Null | Thuộc danh mục `cost_basis` | `per_delivery` |
| `measurement_type` | Bản chất/phương pháp thu được chỉ số hiệu năng | `string` (category) | Bắt buộc | `manufacturer_specification`, `controlled_experiment`, `field_observation` | Không | Không cho phép Null | Chỉ nhận 3 giá trị quy định | `manufacturer_specification` |
| `measurement_context` | Ngữ cảnh đo đạc (tải trọng, pin, gió, địa hình, môi trường) | `string` | Tùy chọn (khuyến nghị mạnh) | Chuỗi văn bản mô tả điều kiện đo | Không | Giữ Null nếu không có | Chuẩn hóa khoảng trắng | `Dual battery, 30 kg payload, sea level` |
| `measurement_year` | Năm công bố thông số hoặc năm thực hiện đo đạc | `int` (Int64) | Bắt buộc | Số nguyên trong `[2015, 2026]` | Năm dương lịch | Không cho phép Null | `2015 <= measurement_year <= 2026` | `2024` |
| `source_name` | Tên nguồn tài liệu | `string` | Bắt buộc | Chuỗi không rỗng | Không | Không cho phép Null | Không để trống | `DJI Official Specifications` |
| `source_url` | URL trực tiếp tới nguồn | `string` | Bắt buộc | URL hợp lệ (`http://` hoặc `https://`) | Không | Không cho phép Null | URL hợp lệ | `https://www.dji.com/flycart-30/specs` |
| `source_type` | Phân loại nguồn dữ liệu | `string` (category) | Bắt buộc | Xem mục *Quy ước chung* | Không | Không cho phép Null | Thuộc danh mục `source_type` chuẩn | `manufacturer_doc` |
| `accessed_at` | Ngày truy cập nguồn | `string` (date) | Bắt buộc | `YYYY-MM-DD` | Ngày ISO | Không cho phép Null | Ngày hợp lệ | `2026-12-15` |
| `notes` | Ghi chú quy đổi đơn vị gốc hoặc giới hạn đo | `string` | Tùy chọn | Chuỗi văn bản | Không | Giữ Null nếu không có | Chuẩn hóa khoảng trắng | `Original range in datasheet: 16 km at full payload` |

---

## 3. Dataset C — Market (`market.csv`)

- **Người thu thập:** M4 (Market Research Analyst)
- **Đơn vị phân tích:** 1 dòng = 1 quan sát thị trường theo năm, quốc gia/khu vực và phân khúc
- **Template:** [market_template.csv](../data/templates/market_template.csv)
- **Đầu ra chuẩn hóa:** `data/processed/market.csv` (kèm khả năng tách riêng tập lịch sử và tập dự báo theo cột `is_forecast`)

| Trường (`column`) | Mô tả | Kiểu dữ liệu | Bắt buộc | Giá trị cho phép | Đơn vị đo | Xử lý Null | Quy tắc kiểm định | Ví dụ định dạng |
|---|---|---|---|---|---|---|---|---|
| `market_record_id` | Mã định danh duy nhất của bản ghi thị trường | `string` | Bắt buộc | Chuỗi không rỗng, duy nhất | Không | Không cho phép Null | Không trùng lặp khóa chính | `MKT-0001` |
| `year` | Năm của quan sát thị trường | `int` (Int64) | Bắt buộc | Số nguyên trong `[2015, 2035]` *(cho phép năm dự báo dài hạn)* | Năm dương lịch | Không cho phép Null | `2015 <= year <= 2035` | `2024` |
| `country_or_region` | Quốc gia hoặc khu vực địa lý của thị trường | `string` | Bắt buộc | Tên quốc gia/khu vực chuẩn (VD: `Global`, `North America`, `United States`, `Vietnam`) | Không | Không cho phép Null | Không để trống; chuẩn hóa tên | `Global` |
| `market_segment` | Phân khúc thị trường drone | `string` | Bắt buộc | Chuỗi chuẩn hóa nhất quán (VD: `drone_logistics`, `cargo_delivery_drones`, `commercial_uas`, `infrastructure_inspection_drones`) | Không | Không cho phép Null | Chuẩn hóa chữ thường dạng snake_case hoặc nhất quán theo từ điển | `drone_logistics` |
| `market_size` | Quy mô thị trường (giá trị hoặc số lượng đội bay) | `float` | Tùy chọn | Số thực `>= 0` | Theo `currency` và `value_unit` | Giữ Null nếu nguồn không cung cấp | `market_size >= 0`; nếu có giá trị tiền tệ thì phải có `currency` và `value_unit` | `1500.0` |
| `revenue` | Doanh thu thị trường | `float` | Tùy chọn | Số thực `>= 0` | Theo `currency` và `value_unit` | Giữ Null nếu nguồn không cung cấp | `revenue >= 0`; nếu có giá trị thì **bắt buộc** có `currency` và `value_unit` | `850.5` |
| `currency` | Mã đơn vị tiền tệ gốc | `string` | Bắt buộc nếu có giá trị tiền tệ | Mã ISO 4217 (`USD`, `EUR`, `VND`, ...) hoặc `COUNT` nếu `value_unit` là `units` (số lượng drone) | ISO 4217 | Giữ Null nếu bản ghi chỉ báo cáo `growth_rate` | Regex `^[A-Z]{3}$` (hoặc `COUNT` cho đếm số lượng) | `USD` |
| `value_unit` | Bội số/đơn vị đo của `market_size` và `revenue` | `string` | Bắt buộc nếu có `market_size` hoặc `revenue` | `unit`, `thousand`, `million`, `billion`, `trillion`, `count`, `thousands_of_units` | Đơn vị bội số | Giữ Null nếu không có `market_size` và `revenue` | Thuộc danh mục `value_unit` chuẩn | `million` |
| `growth_rate` | Tốc độ tăng trưởng (%) | `float` | Tùy chọn | Số thực (có thể âm nếu thị trường suy giảm, VD: `-5.2` hoặc `24.5`) | `%` (phần trăm) | Giữ Null nếu không công bố | Trong khoảng hợp lý `[-100.0, 500.0]`; nếu có thì bắt buộc có `growth_type` | `18.5` |
| `growth_type` | Loại chỉ số tăng trưởng | `string` (category) | Bắt buộc nếu có `growth_rate` | `yoy`, `cagr` | Không | Giữ Null nếu `growth_rate` là Null | Chỉ nhận `yoy` hoặc `cagr` | `cagr` |
| `growth_period_start` | Năm bắt đầu của giai đoạn tính tăng trưởng | `int` (Int64) | Bắt buộc nếu `growth_type = cagr` | Số nguyên trong `[2010, 2035]` | Năm dương lịch | Giữ Null nếu không áp dụng | `growth_period_start < growth_period_end` | `2024` |
| `growth_period_end` | Năm kết thúc của giai đoạn tính tăng trưởng | `int` (Int64) | Bắt buộc nếu `growth_type = cagr` | Số nguyên trong `[2015, 2040]` | Năm dương lịch | Giữ Null nếu không áp dụng | `growth_period_end > growth_period_start` | `2030` |
| `is_forecast` | Đánh dấu bản ghi là số liệu dự báo hay lịch sử | `bool` | Bắt buộc | `true` (dự báo) hoặc `false` (lịch sử/thực tế) | Không | Không cho phép Null | Phải là kiểu boolean hợp lệ | `true` |
| `forecast_base_year` | Năm gốc của mô hình dự báo | `int` (Int64) | Bắt buộc nếu `is_forecast = true` | Số nguyên trong `[2015, 2026]` | Năm dương lịch | Giữ Null khi `is_forecast = false` | Nếu `is_forecast = true`, `forecast_base_year <= year` | `2024` |
| `source_name` | Tên báo cáo hoặc tổ chức phát hành | `string` | Bắt buộc | Chuỗi không rỗng | Không | Không cho phép Null | Không để trống | `FAA Aerospace Forecast` |
| `source_url` | URL nguồn tài liệu | `string` | Bắt buộc | URL hợp lệ (`http://` hoặc `https://`) | Không | Không cho phép Null | URL hợp lệ | `https://www.faa.gov/data_research/aviation/aerospace_forecasts` |
| `source_type` | Phân loại nguồn dữ liệu | `string` (category) | Bắt buộc | Xem mục *Quy ước chung* | Không | Không cho phép Null | Thuộc danh mục `source_type` chuẩn | `government_agency` |
| `accessed_at` | Ngày truy cập nguồn | `string` (date) | Bắt buộc | `YYYY-MM-DD` | Ngày ISO | Không cho phép Null | Ngày hợp lệ | `2026-12-15` |
| `notes` | Ghi chú phương pháp, định nghĩa phân khúc gốc | `string` | Tùy chọn | Chuỗi văn bản | Không | Giữ Null nếu không có | Chuẩn hóa khoảng trắng | `Forecasted commercial fleet size` |
