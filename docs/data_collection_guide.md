# Hướng Dẫn Thu Thập Dữ Liệu (Data Collection Guide)

> **Dự án:** P05 — Drone Analytics  
> **Đối tượng sử dụng:** M2 (Applications), M3 (Performance), M4 (Market)  
> **Phụ trách kiểm định:** M1 (Data Engineer)

---

## 1. Quy tắc vàng khi thu thập dữ liệu

1. **Không bịa đặt dữ liệu:** Nếu một trường không có trong nguồn gốc, **để trống** (`""`), tuyệt đối không tự điền `0`, `"N/A"` hoặc ước đoán cảm tính.
2. **Mọi dòng phải có nguồn kiểm chứng:** Điền đầy đủ `source_name`, `source_url`, `source_type`, và `accessed_at` (định dạng `YYYY-MM-DD`).
3. **Không sửa tên cột trong template:** Sử dụng đúng file mẫu tại `data/templates/` và lưu kết quả thật vào `data/raw/`.
4. **Dùng bảng mã UTF-8 (khuyến nghị UTF-8 không BOM) và dấu phân cách dấu phẩy (`,`):** Nếu dùng Excel/Google Sheets, xuất file bằng *Download -> Comma Separated Values (.csv)*.
5. **Tách biệt dữ liệu mẫu và dữ liệu thật:** Tuyệt đối không sao chép dòng từ `data/sample/` vào `data/raw/`.

---

## 2. Quy ước định dạng chung

| Hạng mục | Quy ước bắt buộc | Ví dụ hợp lệ | Ví dụ KHÔNG hợp lệ |
|---|---|---|---|
| **Mã định danh (ID)** | Chuỗi duy nhất, không dấu cách | `APP-0001`, `PERF-0001`, `MKT-0001` | `1`, `app 1`, trùng ID |
| **Ngày truy cập (`accessed_at`)** | ISO 8601 `YYYY-MM-DD` | `2026-12-15` | `15/12/2026`, `Dec 15` |
| **URL (`source_url`)** | Bắt đầu bằng `http://` hoặc `https://` | `https://www.faa.gov/...` | `faa.gov`, `Google` |
| **Số thập phân** | Dùng dấu chấm `.`, không dùng dấu phẩy ngăn cách hàng nghìn | `1250.5` | `1,250.5` hoặc `1250,5` |
| **Mã quốc gia (`country_code`)** | ISO 3166-1 alpha-2 (2 chữ in hoa) | `US`, `VN`, `RW`, `AU` | `USA`, `Viet Nam` |
| **Tiền tệ (`currency`)** | Mã ISO 4217 (3 chữ in hoa) | `USD`, `EUR`, `VND` | `$`, `dollars` |
| **Giá trị logic (`is_forecast`)** | `true` hoặc `false` | `true`, `false` | `có`, `dự báo` |

---

## 3. Phân loại loại nguồn (`source_type`) chuẩn

Sử dụng một trong các giá trị chuẩn sau cho cột `source_type`:
- `government_agency`: Cơ quan quản lý/chính phủ (FAA, EASA, ICAO, CAAV, cổng dữ liệu mở chính phủ).
- `international_organization`: Tổ chức quốc tế (World Bank, WHO, UNICEF, WEF).
- `peer_reviewed_paper`: Bài báo khoa học bình duyệt (IEEE, Elsevier, MDPI, Springer, v.v.).
- `manufacturer_doc`: Tài liệu/datasheet chính thức từ nhà sản xuất drone.
- `company_report`: Báo cáo chính thức hoặc thông cáo của doanh nghiệp logistics/vận hành drone.
- `market_report`: Báo cáo nghiên cứu thị trường có kiểm chứng nguồn gốc.
- `reputable_media`: Báo chí uy tín (chỉ dùng hỗ trợ xác nhận mốc thời gian/sự kiện khi nguồn sơ cấp không có bảng dữ liệu, và phải ghi chú rõ trong `notes`).

---

## 4. Hướng dẫn thu thập riêng theo từng Dataset

### 4.1. Dataset A — `applications` (M2)
- **Template:** `data/templates/applications_template.csv`
- **File nộp:** `data/raw/applications.csv`
- **Quy tắc đơn vị:** 1 dòng = 1 dự án/chương trình triển khai độc lập.
- **Lưu ý đặc biệt:**
  - `application_type` chỉ nhận 1 trong 4 giá trị: `cargo`, `traffic`, `surveying`, `rescue`.
  - `project_status` chỉ nhận: `announced`, `pilot`, `active`, `completed`, `cancelled`, `unknown`.
  - `year_type` ghi rõ năm đó là năm gì (ví dụ: `launch_year`, `announcement_year`, `report_year`, `pilot_start_year`).
  - `latitude` phải trong khoảng `[-90, 90]`, `longitude` trong `[-180, 180]`; nếu không có tọa độ chính xác thì để trống cả hai.

### 4.2. Dataset B — `performance` (M3)
- **Template:** `data/templates/performance_template.csv`
- **File nộp:** `data/raw/performance.csv`
- **Quy tắc đơn vị:** 1 dòng = 1 quan sát hiệu năng của 1 mẫu drone trong 1 ngữ cảnh đo cụ thể.
- **Lưu ý đặc biệt:**
  - Bắt buộc phân loại `measurement_type`: `manufacturer_specification`, `controlled_experiment`, hoặc `field_observation`.
  - Điền rõ `measurement_context` (ví dụ: *"Dual battery mode, full 30 kg payload, sea level, no wind"*).
  - Nếu điền `operating_cost`, bắt buộc phải điền kèm `currency` và `cost_basis` (ví dụ: `per_flight`, `per_km`, `per_hour`, `per_delivery`).
  - Quy đổi sẵn các đơn vị đo vật lý về đơn vị chuẩn (`kg`, `km`, `min`) nếu nguồn dùng `lb`/`mi`/`hr` và ghi chú số gốc trong `notes` (hoặc giữ nhất quán theo hướng dẫn trong `data_dictionary.md`).

### 4.3. Dataset C — `market` (M4)
- **Template:** `data/templates/market_template.csv`
- **File nộp:** `data/raw/market.csv`
- **Quy tắc đơn vị:** 1 dòng = 1 quan sát thị trường theo năm, khu vực và phân khúc.
- **Lưu ý đặc biệt:**
  - Phải điền `is_forecast` (`true` hoặc `false`). Nếu `is_forecast = true`, phải có `forecast_base_year` (năm gốc dự báo <= `year`).
  - Nếu điền `market_size` hoặc `revenue`, bắt buộc điền `currency` và `value_unit` (ví dụ: `million`, `billion`, `unit`).
  - Nếu điền `growth_rate`, phải ghi rõ `growth_type` (`yoy` hoặc `cagr`), và với `cagr` phải có `growth_period_start < growth_period_end`.
  - Giữ tên `market_segment` nhất quán giữa các năm (ví dụ: `drone_logistics`, `cargo_delivery_drones`, `commercial_uas`, `infrastructure_inspection_drones`).

---

## 5. Quy trình kiểm tra trước khi nộp dữ liệu cho M1

Trước khi tạo Pull Request hoặc gửi file cho M1, thành viên chạy lệnh kiểm tra cục bộ:

```bash
python -m src.pipeline --input-dir data/raw --output-dir data/processed
```

Kiểm tra báo cáo chất lượng sinh ra tại `reports/quality/` và xử lý các bản ghi bị từ chối trong `data/interim/rejected_*.csv` (nếu có).
