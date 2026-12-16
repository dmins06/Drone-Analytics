# Đánh Giá Khả Thi & Danh Mục Nguồn Dữ Liệu (Data Feasibility Check)

> **Dự án:** P05 — Drone Analytics  
> **Phụ trách:** M1 — Data Engineer  
> **Ngày kiểm tra gần nhất:** 2026-12-15  
> **Nguyên tắc:** Chỉ liệt kê URL đã được xác minh truy cập thực tế; mọi nguồn chưa kiểm chứng tập dữ liệu chi tiết được đánh dấu rõ là ứng viên chưa kiểm chứng (`UNVERIFIED CANDIDATE`).

---

## 1. Danh mục nguồn dữ liệu đã xác minh cổng truy cập (Verified Portals & Sources)

| # | Tên nguồn | URL chính thức | Tên tập dữ liệu / Ấn phẩm | Chỉ số có thể khai thác | Phạm vi địa lý | Phạm vi thời gian | Hạn chế truy cập | Điều kiện bản quyền / Giấy phép | Hạn chế độ tin cậy | Ngày truy cập |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **FAA — UAS Data Delivery System (UDDS)** | https://udds-faa.opendata.arcgis.com/ | FAA UDDS Open Data Portal (UAS Facility Maps, FRIA, Airspace Restrictions) | Bản đồ vùng bay UAS, hạn chế không phận, vị trí FRIA (định dạng CSV, JSON, KML, Shapefile) | Hoa Kỳ (US) | Cập nhật liên tục (hiện hành) | Miễn phí, công khai | Dữ liệu công của Chính phủ Hoa Kỳ (Public Domain) | Tập trung vào không phận/quy định, không chứa dữ liệu chi phí hay doanh thu doanh nghiệp | 2026-12-15 |
| 2 | **FAA — Aerospace Forecasts** | https://www.faa.gov/data_research/aviation/aerospace_forecasts | FAA Aerospace Forecasts (chuyên mục UAS / Drones & Remote Pilots) | Số lượng drone thương mại/giải trí đăng ký, phi công từ xa, dự báo đội bay UAS | Hoa Kỳ (US) | Nhiều năm lịch sử + dự báo dài hạn | Miễn phí, công khai (PDF/bảng số liệu) | Dữ liệu công của Chính phủ Hoa Kỳ (Public Domain) | Dữ liệu cấp quốc gia Hoa Kỳ; phần dự báo cần gắn `is_forecast = True` | 2026-12-15 |
| 3 | **EASA — Drones & Air Mobility** | https://www.easa.europa.eu/en/domains/drones-air-mobility | Easy Access Rules for UAS, khung pháp lý Open/Specific/Certified | Quy định vận hành, phân loại rủi ro, tài liệu hướng dẫn triển khai giao hàng/vận tải bằng drone | Liên minh châu Âu (EU) | 2019–2026 | Miễn phí, công khai | Chính sách tái sử dụng tài liệu công của EU (cần trích nguồn EASA) | Chủ yếu là văn bản pháp lý và định hướng kỹ thuật, ít bảng dữ liệu định lượng dạng CSV | 2026-12-15 |
| 4 | **ICAO — UAS Toolkit** | https://www.icao.int/safety/UA/UASToolkit/Pages/default.aspx | ICAO Unmanned Aircraft Systems (UAS) Toolkit | Hướng dẫn khung pháp lý quốc tế, thực hành tốt về tích hợp UAS dân sự | Toàn cầu | Cập nhật định kỳ | Miễn phí, công khai | Bản quyền ICAO — chỉ dùng tham khảo và trích dẫn học thuật | Tài liệu định tính/pháp lý, không phải cơ sở dữ liệu thống kê dự án | 2026-12-15 |
| 5 | **World Bank — Documents & Reports / OKR** | https://documents.worldbank.org và https://openknowledge.worldbank.org | *Unlocking the Lower Skies (East Africa)*; *Playbook for Enabling Civilian Drone Operations*; *Drones for Development (LAC)* | Dự án giao hàng y tế/nhân đạo, mô hình so sánh chi phí-lợi ích, bối cảnh pháp lý và logistics vùng sâu | Châu Phi, Mỹ Latinh, Đông Nam Á (Timor-Leste) và toàn cầu | ~2017–2025 | Miễn phí, công khai (PDF) | Thường theo giấy phép CC BY 3.0 IGO (kiểm tra từng báo cáo cụ thể) | Dữ liệu trích xuất thủ công từ báo cáo nghiên cứu tình huống; phạm vi theo từng dự án | 2026-12-15 |
| 6 | **US Open Data Portal (Data.gov)** | https://www.data.gov (danh mục: https://catalog.data.gov) | Cổng dữ liệu mở Chính phủ Hoa Kỳ (tìm kiếm theo từ khóa `UAS`, `drone`, `transportation`) | Tập dữ liệu mở liên quan giao thông, khảo sát hạ tầng, thử nghiệm UAS của cơ quan công | Hoa Kỳ (US) | Đa giai đoạn | Miễn phí, công khai | Tùy từng tập dữ liệu (đa số US Public Domain / CC0) | Chất lượng và độ cập nhật không đồng đều giữa các cơ quan đăng tải | 2026-12-15 |
| 7 | **European Data Portal (data.europa.eu)** | https://data.europa.eu | Cổng dữ liệu mở Liên minh châu Âu | Tập dữ liệu công về giao thông thông minh, không phận, dự án nghiên cứu EU liên quan UAS | Liên minh châu Âu (EU) | Đa giai đoạn | Miễn phí, công khai | Tùy từng tập dữ liệu (CC BY, Open Data Commons, v.v.) | Cần lọc kỹ để tránh trùng lặp giữa cổng quốc gia và cổng EU | 2026-12-15 |
| 8 | **DJI Official Product Specifications** | https://www.dji.com/flycart-30/specs | Tài liệu thông số kỹ thuật chính thức (ví dụ: DJI FlyCart 30) | Tải trọng tối đa (`payload_kg`), tầm bay (`flight_range_km`), thời lượng bay (`flight_duration_min`), tốc độ, khả năng kháng gió | Toàn cầu (thiết bị thương mại) | Theo năm ra mắt sản phẩm | Miễn phí, công khai | Bản quyền nhà sản xuất — trích dẫn cho mục đích nghiên cứu | **Thông số trong điều kiện lý tưởng của nhà sản xuất** (`manufacturer_specification`), không tương đương hiệu năng thực địa | 2026-12-15 |
| 9 | **Zipline Official Website** | https://www.zipline.com | Trang thông tin chính thức của Zipline | Thông tin triển khai giao hàng y tế và thương mại, khu vực hoạt động, cột mốc dự án | Toàn cầu (Rwanda, Ghana, Mỹ, Nhật Bản, v.v.) | 2016–2026 | Miễn phí, công khai | Bản quyền doanh nghiệp — trích dẫn nguồn chính thức | Tài liệu truyền thông doanh nghiệp có thể nhấn mạnh thành tựu, cần đối chiếu chéo với báo cáo độc lập | 2026-12-15 |
| 10 | **Wing Official Website** | https://wing.com | Trang thông tin chính thức của Wing (Alphabet) | Thông tin triển khai giao hàng chặng cuối, khu vực vận hành, năng lực giao hàng | Úc, Hoa Kỳ, châu Âu | 2019–2026 | Miễn phí, công khai | Bản quyền doanh nghiệp — trích dẫn nguồn chính thức | Tài liệu doanh nghiệp; cần ghi rõ ngày truy cập và loại nguồn `official_company_report` | 2026-12-15 |

---

## 2. Nguồn ứng viên chưa kiểm chứng tập dữ liệu chi tiết (Unverified Candidates)

Các nhóm nguồn sau có tiềm năng cao cho M2, M3, M4 nhưng **chưa xác minh URL tập dữ liệu cụ thể** ở giai đoạn khởi tạo; thành viên phụ trách cần tự kiểm chứng URL và điền đầy đủ metadata khi thu thập:

| Nhóm nguồn | Vai trò đề xuất | Trạng thái | Lưu ý khi kiểm chứng |
|---|---|---|---|
| **Bài báo khoa học bình duyệt** (IEEE Xplore, ScienceDirect, MDPI *Drones*, TRB, Google Scholar) | M2 (dự án), M3 (thực nghiệm `controlled_experiment` & `field_observation`) | `UNVERIFIED CANDIDATE` | Ưu tiên bài báo Open Access hoặc bản truy cập qua thư viện trường; ghi rõ DOI/URL gốc |
| **Nhà sản xuất drone khác** (Matternet, Swoop Aero, Wingcopter, Autel, Skydio, EHang) | M3 (thông số kỹ thuật) | `UNVERIFIED CANDIDATE` | Chỉ lấy từ trang thông số chính thức của hãng, gắn `manufacturer_specification` |
| **Báo cáo doanh nghiệp logistics** (UPS Flight Forward, Amazon Prime Air, DHL, SF Express, Meituan) | M2 (dự án triển khai), M4 (bối cảnh thị trường) | `UNVERIFIED CANDIDATE` | Chỉ dùng thông cáo báo chí chính thức hoặc báo cáo thường niên, tránh blog tổng hợp không rõ nguồn |
| **Báo cáo thị trường có kiểm chứng** (Drone Industry Insights — DRONEII, Statista, PwC, McKinsey, Grand View Research bản tóm tắt công khai) | M4 (Dataset C — Market) | `UNVERIFIED CANDIDATE` | Nhiều báo cáo trả phí (paywall). Chỉ trích xuất số liệu có trong bản tóm tắt công khai chính thức; ghi rõ `is_forecast` và `forecast_base_year`; **không lấy số liệu không rõ phương pháp** |
| **Nguồn pháp lý & báo chí chính thống tại Việt Nam** (Cổng thông tin Chính phủ, Bộ GTVT/Bộ Xây dựng, Cục Hàng không Việt Nam — CAAV, Nghị định về tàu bay không người lái) | Toàn nhóm (RQ7 — Việt Nam) | `UNVERIFIED CANDIDATE` | Kiểm chứng trực tiếp trên cổng `.gov.vn` trước khi trích dẫn |

---

## 3. Phân loại mức độ khả thi của các chỉ số (Indicator Feasibility)

| Nhóm chỉ số | Dataset | Mức độ khả thi | Đánh giá & Lý do |
|---|---|---|---|
| Tên dự án, tổ chức, quốc gia, năm triển khai, loại ứng dụng | Dataset A (`applications`) | **High availability** | Phong phú trên báo cáo World Bank, thông cáo chính thức, bài báo khoa học và cổng tin chính thống |
| Tải trọng (`payload_kg`), tầm bay (`flight_range_km`), thời lượng bay (`flight_duration_min`) từ nhà sản xuất | Dataset B (`performance`) | **High availability** | Công bố rõ ràng trên datasheet chính thức của các hãng drone |
| Trạng thái dự án (`project_status`), tọa độ địa lý (`latitude`, `longitude`) | Dataset A (`applications`) | **Medium availability** | Một số dự án thử nghiệm không công bố cập nhật sau khi kết thúc; tọa độ có thể chỉ có ở cấp thành phố/khu vực |
| Thời gian giao hàng thực tế (`delivery_time_min`) và đo đạc thực địa (`field_observation`) | Dataset B (`performance`) | **Medium availability** | Có trong bài báo khoa học và nghiên cứu tình huống World Bank/doanh nghiệp nhưng không đầy đủ cho mọi mẫu drone |
| Số lượng drone đăng ký, dự báo đội bay UAS (ví dụ: FAA) | Dataset C (`market`) | **Medium availability** | Có sẵn từ cơ quan hàng không (như FAA), nhưng phạm vi địa lý thường chỉ giới hạn ở một số quốc gia lớn |
| Chi phí vận hành (`operating_cost`) theo chuyến bay / km / giờ | Dataset B (`performance`) | **Low availability** | Doanh nghiệp ít công bố chi phí vận hành thực tế do bí mật kinh doanh; chủ yếu là ước tính mô hình từ bài báo học thuật hoặc World Bank |
| Doanh thu thực tế (`revenue`) và quy mô thị trường (`market_size`) theo từng phân khúc hẹp | Dataset C (`market`) | **Low availability** | Phần lớn báo cáo chi tiết bị khóa trả phí (paywall) và có sự chênh lệch định nghĩa phân khúc giữa các tổ chức nghiên cứu |
| Dữ liệu định lượng chi tiết riêng cho thị trường drone logistics Việt Nam | Dataset A / C | **Not yet verified** | Cần M2 và M4 khảo sát trực tiếp nguồn trong nước trước khi kết luận khả năng định lượng |

---

## 4. Chỉ số thay thế đề xuất (Alternative / Proxy Indicators)

Khi không thu thập được đầy đủ dữ liệu đáng tin cậy về **chi phí vận hành (`operating_cost`)** hoặc **doanh thu thị trường (`revenue`)**, nhóm sử dụng các chỉ số thay thế sau (với điều kiện ghi rõ định nghĩa trong `notes` và không đánh tráo khái niệm):

1. **Thay thế cho `operating_cost` (M3):**
   - Năng suất tải trọng — cự ly (payload-range capability: `payload_kg` và `flight_range_km`).
   - Tỷ lệ rút ngắn thời gian giao hàng so với vận tải đường bộ (từ các nghiên cứu tình huống thực nghiệm).
   - Mức tiêu thụ năng lượng / dung lượng pin (nếu ghi nhận thêm trong `notes`).
2. **Thay thế cho `revenue` / `market_size` chi tiết (M4):**
   - Số lượng drone thương mại đăng ký và số phi công điều khiển từ xa được cấp phép (từ báo cáo FAA / cơ quan hàng không).
   - Tốc độ tăng trưởng (`growth_rate` dạng `yoy` hoặc `cagr`) công bố trong bản tóm tắt công khai của báo cáo thị trường uy tín.
   - Tần suất dự án triển khai và số lượng chuyến bay tích lũy được công bố chính thức bởi các đơn vị vận hành (dùng để đối chiếu xu hướng ở tầng ứng dụng, không ghi nhầm thành doanh thu).
