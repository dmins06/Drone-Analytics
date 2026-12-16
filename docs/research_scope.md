# Phạm Vi Nghiên Cứu (Research Scope — T01)

> **Trạng thái:** Đang chờ nhóm phê duyệt (`PENDING_APPROVAL`)  
> **Dự án:** P05 — Drone Analytics (*Phân tích xu hướng ứng dụng Drone trong giao thông và Logistics*)  
> **Người đề xuất:** M1 — Lê Hoàng Duy Minh (Team Leader & Data Engineer)  
> **Ngày cập nhật:** 2026-12-16

---

## 1. Bối cảnh vấn đề, lý do nghiên cứu & mục tiêu

### 1.1. Bối cảnh vấn đề & lý do học thuật (Problem Statement & Academic Rationale)
Trong thập kỷ qua, thiết bị bay không người lái dân sự (Drone / UAS — Unmanned Aircraft Systems) đã chuyển dịch từ công nghệ thử nghiệm sang triển khai thực tế trong giao thông và chuỗi cung ứng: giao hàng chặng cuối (last-mile delivery), vận chuyển vật tư y tế đến vùng chia cắt, giám sát lưu lượng giao thông, khảo sát hạ tầng cầu đường và ứng cứu khẩn cấp. Tuy nhiên, dữ liệu công khai hiện nay bị phân mảnh qua nhiều nguồn có mức độ tin cậy khác nhau (tài liệu kỹ thuật của nhà sản xuất, báo cáo cơ quan hàng không, bài báo khoa học, nghiên cứu tình huống của tổ chức quốc tế và báo cáo thị trường thương mại).

Việc thiếu chuẩn hóa thường dẫn đến ba sai lệch phương pháp luận phổ biến trong các phân tích thứ cấp:
1. **Đánh đồng đơn vị phân tích:** Trộn lẫn cấp độ *dự án triển khai*, *mẫu drone*, *chuyến bay đơn lẻ* và *quy mô thị trường vĩ mô* vào cùng một bảng tổng hợp.
2. **Nhầm lẫn giữa thông số lý tưởng và vận hành thực tế:** Gộp chung thông số công bố từ nhà sản xuất với kết quả đo đạc thực địa hoặc thực nghiệm có kiểm soát.
3. **Trộn lẫn lịch sử và dự báo:** Không tách bạch số liệu thị trường đã quan sát với các con số dự báo giả định của đơn vị tư vấn, hoặc suy diễn số liệu tại Việt Nam/Đông Nam Á khi bằng chứng định lượng còn hạn chế.

Dự án **P05 — Drone Analytics** được thiết kế nhằm giải quyết khoảng trống trên bằng cách xây dựng bộ dữ liệu đa tầng có kiểm chứng nguồn gốc (provenance-first), minh bạch giới hạn dữ liệu và trả lời có hệ thống các câu hỏi nghiên cứu gắn với bối cảnh toàn cầu lẫn Việt Nam/Đông Nam Á.

### 1.2. Mục tiêu nghiên cứu
Dự án nhằm phân tích một cách có hệ thống xu hướng ứng dụng thiết bị bay không người lái (Drone / UAS) trong lĩnh vực **giao thông và logistics dân sự**, dựa trên dữ liệu thực nghiệm và tài liệu có nguồn gốc kiểm chứng được.

Các kết quả nghiên cứu phục vụ ba nhánh phân tích độc lập:
1. **Ứng dụng triển khai (M2):** Xu hướng ứng dụng theo thời gian, nhóm ứng dụng và phân bố địa lý.
2. **Hiệu năng vận hành (M3):** Năng lực kỹ thuật, hiệu năng thực tế và giới hạn vận hành của các dòng drone.
3. **Thị trường (M4):** Quy mô, tăng trưởng lịch sử, dự báo và bối cảnh triển khai tại Việt Nam / Đông Nam Á.

---

## 2. Phạm vi đề xuất & tiêu chí chọn lọc (Inclusion / Exclusion Criteria)

### 2.1. Khung phạm vi tổng quát (`PENDING_APPROVAL`)

| Hạng mục | Đề xuất ban đầu | Trạng thái phê duyệt |
|---|---|---|
| **Giai đoạn nghiên cứu** | **2015–2026** | `PENDING_APPROVAL` |
| **Phạm vi địa lý** | **Toàn cầu**, kèm góc nhìn **Việt Nam và Đông Nam Á** ở những nội dung có đủ bằng chứng dữ liệu | `PENDING_APPROVAL` |
| **Đối tượng trọng tâm** | Ứng dụng **drone dân sự** trong giao thông và logistics | `PENDING_APPROVAL` |
| **Phạm vi loại trừ** | Loại trừ các ứng dụng **quân sự** không liên quan, drone giải trí thuần túy, nghệ thuật/trình diễn ánh sáng, và nông nghiệp không gắn với chuỗi vận tải | `PENDING_APPROVAL` |

> **Lưu ý về góc nhìn Việt Nam & Đông Nam Á:** Không ép buộc suy diễn hoặc bịa đặt số liệu nếu nguồn công khai tại Việt Nam còn hạn chế. Trường hợp thiếu dữ liệu định lượng, nhóm sẽ ghi nhận rõ là khoảng trống dữ liệu và kết hợp phân tích khung pháp lý/bối cảnh thực tế từ nguồn chính thống.

### 2.2. Bảng tiêu chí chọn lọc và loại trừ chi tiết (`PENDING_APPROVAL`)

| Tiêu chí | Tiêu chí chọn lọc (Inclusion Criteria) | Tiêu chí loại trừ (Exclusion Criteria) | Trạng thái |
|---|---|---|---|
| **Lĩnh vực ứng dụng** | Thuộc 1 trong 4 nhóm: `cargo`, `traffic`, `surveying` (hạ tầng giao thông), hoặc `rescue` (gắn với sự cố/tuyến giao thông) | Ứng dụng quân sự/quốc phòng, giải trí cá nhân, quay phim thương mại/trình diễn ánh sáng, nông nghiệp thuần túy không thuộc chuỗi vận tải | `PENDING_APPROVAL` |
| **Khung thời gian** | Dữ liệu dự án, hiệu năng gắn năm hoặc quan sát thị trường có mốc thời gian trong giai đoạn **2015–2026** (riêng `forecast_base_year` với dữ liệu dự báo phải `<= year`) | Dữ liệu trước năm 2015 hoặc tài liệu không xác định được mốc thời gian/năm tham chiếu | `PENDING_APPROVAL` |
| **Phạm vi địa lý** | Triển khai/thị trường ở phạm vi **Toàn cầu**, ưu tiên đối chiếu thêm **Việt Nam & Đông Nam Á** nơi có nguồn định lượng hoặc văn bản pháp lý xác thực | Tin đồn địa phương không rõ quốc gia/khu vực; suy diễn số liệu Việt Nam từ thị trường khác mà không có bằng chứng | `PENDING_APPROVAL` |
| **Chất lượng & nguồn gốc** | Có đầy đủ `source_name`, `source_url` (HTTP/HTTPS hợp lệ), `source_type` chuẩn và `accessed_at`; ưu tiên cơ quan quản lý, tổ chức quốc tế, bài báo bình duyệt, datasheet/báo cáo chính thức | Blog tổng hợp không dẫn nguồn sơ cấp, số liệu bị che sau paywall không có bản tóm tắt công khai, hoặc nội dung do AI/người dùng tự bịa đặt | `PENDING_APPROVAL` |
| **Đơn vị phân tích** | Tách biệt rõ 1 dòng = 1 đơn vị chuẩn của từng dataset (`Project`, `Performance observation`, `Market observation`) | Bản ghi gộp nhiều dự án hoặc gộp chung thông số nhiều mẫu drone không tách ngữ cảnh đo | `PENDING_APPROVAL` |
| **Tính minh bạch định lượng** | Dữ liệu thiếu để giá trị rỗng (`""`); giữ nguyên đơn vị tiền tệ (`currency`) hoặc quy đổi có tỷ giá/ngày ghi nhận rõ; tách `is_forecast` | Bản ghi tự ý điền `0` cho trường thiếu, trộn lẫn số thực tế và số dự báo không gắn nhãn, hoặc dùng dữ liệu `SYNTHETIC` từ `data/sample/` | `PENDING_APPROVAL` |

---

## 3. Phân loại nhóm ứng dụng (Application Categories — `PENDING_APPROVAL`)

Toàn bộ dự án chuẩn hóa 4 nhóm ứng dụng cốt lõi trong giao thông và logistics (trạng thái phê duyệt: `PENDING_APPROVAL`):

| Mã chuẩn (`application_type`) | Tên tiếng Anh | Tên tiếng Việt | Mô tả phạm vi | Trạng thái |
|---|---|---|---|---|
| `cargo` | Cargo and delivery | Vận chuyển hàng hóa & giao hàng | Giao hàng chặng cuối (last-mile), vận chuyển vật tư y tế, bưu phẩm, hàng hóa thương mại hoặc chuỗi cung ứng bằng drone | `PENDING_APPROVAL` |
| `traffic` | Traffic monitoring | Giám sát giao thông | Theo dõi lưu lượng, phát hiện ùn tắc, phân tích hành vi giao thông, hỗ trợ điều phối giao thông đô thị và cao tốc | `PENDING_APPROVAL` |
| `surveying` | Transportation infrastructure surveying | Khảo sát & giám sát hạ tầng giao thông | Kiểm tra cầu, đường bộ, đường sắt, cảng biển, hành lang giao thông, lập bản đồ/mô hình 3D hạ tầng | `PENDING_APPROVAL` |
| `rescue` | Transportation-related emergency response and rescue | Ứng cứu khẩn cấp & cứu hộ liên quan giao thông | Hỗ trợ xử lý tai nạn giao thông, vận chuyển vật tư cứu hộ khẩn cấp đến điểm chia cắt giao thông, tìm kiếm cứu nạn dọc tuyến vận tải | `PENDING_APPROVAL` |

---

## 4. Câu hỏi nghiên cứu & ánh xạ thực hiện (RQ1–RQ7 — `PENDING_APPROVAL`)

### 4.1. Danh sách 7 câu hỏi nghiên cứu đề xuất (`PENDING_APPROVAL`)

1. **RQ1 (Xu hướng theo thời gian — M2):** Các ứng dụng drone được ghi nhận trong giao thông và logistics đã thay đổi như thế nào trong giai đoạn 2015–2026?
2. **RQ2 (Cơ cấu ứng dụng — M2):** Những nhóm ứng dụng giao thông và logistics nào được ghi nhận phổ biến nhất?
3. **RQ3 (Phân bố địa lý — M2):** Những quốc gia và khu vực nào có nhiều dự án/triển khai drone được ghi nhận nhất?
4. **RQ4 (Năng lực & giới hạn — M3):** Các năng lực vận hành và giới hạn kỹ thuật chính của drone (tải trọng, tầm bay, thời lượng bay, chi phí) là gì?
5. **RQ5 (So sánh hiệu năng theo ứng dụng — M3):** Các chỉ số hiệu năng drone thay đổi như thế nào giữa các nhóm ứng dụng (`cargo`, `traffic`, `surveying`, `rescue`), và có sự khác biệt nào giữa thông số nhà sản xuất với đo đạc thực địa?
6. **RQ6 (Phát triển thị trường — M4):** Thị trường drone liên quan đến giao thông và logistics đã phát triển ra sao (tách biệt rõ số liệu lịch sử và dự báo)?
7. **RQ7 (Cơ hội & rào cản tại Việt Nam — Toàn nhóm):** Đâu là các cơ hội và rào cản chính (pháp lý, hạ tầng không lưu tầm thấp, chi phí, kỹ thuật) khi ứng dụng drone trong giao thông và logistics tại Việt Nam?

### 4.2. Bảng ánh xạ RQ1–RQ7 theo Dataset, Thành viên phụ trách & Vòng đời 7 bước (`PENDING_APPROVAL`)

| Mã RQ | Trọng tâm câu hỏi | Dataset chính | Thành viên phụ trách (Lead) | Trường dữ liệu / Chỉ số trọng tâm | Bước vòng đời liên quan (1–7) | Trạng thái |
|---|---|---|---|---|---|---|
| **RQ1** | Xu hướng triển khai theo thời gian (2015–2026) | `applications` (Dataset A) | **M2** | `year`, `year_type`, `project_status`, `application_type` | Bước 2 (Thu thập), Bước 3 (QA), Bước 4 (EDA), Bước 6 (Dashboard M5), Bước 7 (Báo cáo) | `PENDING_APPROVAL` |
| **RQ2** | Cơ cấu theo 4 nhóm ứng dụng | `applications` (Dataset A) | **M2** | `application_type`, `organization`, `project_status` | Bước 2, Bước 3, Bước 4, Bước 6, Bước 7 | `PENDING_APPROVAL` |
| **RQ3** | Phân bố địa lý theo quốc gia & khu vực | `applications` (Dataset A) | **M2** | `country`, `country_code`, `region`, `location`, `latitude`, `longitude` | Bước 2, Bước 3, Bước 4, Bước 6, Bước 7 | `PENDING_APPROVAL` |
| **RQ4** | Năng lực kỹ thuật & giới hạn vận hành | `performance` (Dataset B) | **M3** | `payload_kg`, `flight_range_km`, `flight_duration_min`, `operating_cost`, `currency`, `cost_basis` | Bước 2, Bước 3, Bước 4, Bước 5 (chỉ xét nếu đạt Gate), Bước 6, Bước 7 | `PENDING_APPROVAL` |
| **RQ5** | So sánh hiệu năng theo ứng dụng & loại đo lường | `performance` (Dataset B) | **M3** | `application_type`, `measurement_type`, `measurement_context`, các chỉ số hiệu năng | Bước 2, Bước 3, Bước 4, Bước 6, Bước 7 | `PENDING_APPROVAL` |
| **RQ6** | Quy mô, tăng trưởng lịch sử & dự báo thị trường | `market` (Dataset C) | **M4** | `market_size`, `revenue`, `growth_rate`, `growth_type`, `is_forecast`, `forecast_base_year`, `currency` | Bước 2, Bước 3, Bước 4, Bước 5 (chỉ xét nếu đạt Gate), Bước 6, Bước 7 | `PENDING_APPROVAL` |
| **RQ7** | Cơ hội & rào cản tại Việt Nam / Đông Nam Á | Tổng hợp `applications` + `market` + tài liệu pháp lý `.gov.vn` | **Toàn nhóm** (M4 điều phối bối cảnh VN/SEA, M2/M3 bổ sung bằng chứng, M1 tổng hợp) | `country_code = VN` / `region = Southeast Asia`, văn bản quy phạm pháp luật, khung không lưu tầm thấp | Bước 2, Bước 4 (phân tích định tính & định lượng nếu có), Bước 6, Bước 7 | `PENDING_APPROVAL` |

---

## 5. Đơn vị phân tích (Units of Analysis)

> **NGUYÊN TẮC BẮT BUỘC:** Tuyệt đối **không đánh đồng** hoặc gộp chung các đơn vị phân tích khác nhau vào cùng một bảng dữ liệu.

| Đơn vị phân tích | Dataset tương ứng | Định nghĩa | Ví dụ |
|---|---|---|---|
| **Project (Dự án)** | Dataset A — `applications` | Một sáng kiến, chương trình thử nghiệm, hoặc triển khai thực tế cụ thể gắn với tổ chức, địa điểm và mốc thời gian | Chương trình giao hàng y tế thử nghiệm của một tổ chức tại một địa phương cụ thể |
| **Drone model (Mẫu drone)** | Tham chiếu trong Dataset B | Một dòng/mẫu thiết bị bay cụ thể do một nhà sản xuất công bố | DJI FlyCart 30 |
| **Performance observation (Quan sát hiệu năng)** | Dataset B — `performance` | Một bản ghi đo lường hoặc thông số kỹ thuật của một mẫu drone trong một ngữ cảnh cụ thể (`manufacturer_specification`, `controlled_experiment`, hoặc `field_observation`) | Thời lượng bay tối đa khi mang tải 30 kg theo tài liệu nhà sản xuất |
| **Flight (Chuyến bay)** | Đơn vị sự kiện chi tiết (nếu có trong thực địa) | Một lượt cất/hạ cánh đơn lẻ; không được cộng gộp trực tiếp với cấp độ Dự án (`Project`) | Một chuyến giao hàng từ trung tâm đến điểm nhận |
| **Organization (Tổ chức)** | Thuộc tính trong Dataset A / B | Đơn vị vận hành, nhà sản xuất, cơ quan quản lý hoặc đối tác triển khai | Một doanh nghiệp logistics hoặc cơ quan giao thông |
| **Market observation (Quan sát thị trường)** | Dataset C — `market` | Một điểm dữ liệu quy mô, doanh thu hoặc tốc độ tăng trưởng của một phân khúc thị trường tại một khu vực và năm cụ thể (có phân biệt lịch sử và dự báo) | Doanh thu thị trường drone logistics khu vực Bắc Mỹ năm 2023 |

---

## 6. Cổng kiểm định khả thi cho Bước 5 — Mô hình hóa dự báo (`PENDING_APPROVAL`)

> **NGUYÊN TẮC ĐIỀU KIỆN:** **Chỉ xây dựng mô hình dự báo (Bước 5) khi dữ liệu thật thu thập được phù hợp về mặt thống kê và phương pháp luận.** Tuyệt đối không chạy mô hình trên dữ liệu `SYNTHETIC` hoặc ép khớp mô hình trên tập dữ liệu quá nhỏ/thiếu đồng nhất để lấy kết quả hình thức.

Để chuyển Bước 5 từ trạng thái *chờ đánh giá* sang *được phép triển khai*, tập dữ liệu thật sau Bước 3 (Cleaning & Validation) phải đồng thời thỏa mãn **toàn bộ** các tiêu chí ngưỡng đề xuất sau (`PENDING_APPROVAL`):

| Tiêu chí kiểm định | Ngưỡng tối thiểu đề xuất | Cơ sở phương pháp luận | Trạng thái |
|---|---|---|---|
| **1. Cỡ mẫu tối thiểu (Minimum Sample Size)** | - Với mô hình chuỗi thời gian thị trường (`market`): tối thiểu **8–10 năm lịch sử liên tiếp** (`is_forecast = False`) cho cùng một cặp `(market_segment, region)` và cùng `value_unit`.<br>- Với mô hình bảng (`applications` hoặc `performance`): tối thiểu **30 quan sát độc lập hợp lệ** cho mỗi nhánh mô hình hóa, đảm bảo tỷ lệ số quan sát trên mỗi biến giải thích tối thiểu `>= 10:1`. | Tránh hiện tượng quá khớp (overfitting) và khoảng tin cậy quá rộng khiến mô hình mất giá trị diễn giải. | `PENDING_APPROVAL` |
| **2. Tỷ lệ khuyết thiếu (Completeness)** | Tỷ lệ thiếu ở biến mục tiêu và các biến đầu vào chính không vượt quá **20%** (tuyệt đối không tự điền `0` hay nội suy giả tạo để đủ mẫu). | Bảo toàn phân phối thực nghiệm; tránh sai lệch do quy gán (imputation bias). | `PENDING_APPROVAL` |
| **3. Tính đồng nhất đơn vị & ngữ cảnh** | - Không gộp chung `manufacturer_specification` với `field_observation` vào cùng một biến mục tiêu nếu không kiểm soát phân tầng.<br>- Không dùng các dòng `is_forecast = True` làm dữ liệu huấn luyện hoặc kiểm định.<br>- Đồng nhất đơn vị đo (`kg`, `km`, `min`) và đơn vị tiền tệ (`currency`). | Ngăn chặn sai lệch khái niệm ("dự báo dựa trên dự báo" hoặc trộn lý tưởng với thực địa). | `PENDING_APPROVAL` |
| **4. Độ phủ nguồn & kiểm soát rò rỉ dữ liệu** | Dữ liệu không phụ thuộc vào duy nhất 1 nguồn thứ cấp có nguy cơ thiên lệch; không trùng lặp dự án/mẫu drone giữa tập train và tập test (group split theo `drone_model` hoặc `project_id` nếu cần). | Đảm bảo khả năng khái quát hóa và ngăn ngừa rò rỉ dữ liệu (data leakage). | `PENDING_APPROVAL` |

**Quy tắc dự phòng (Fallback Rule — `PENDING_APPROVAL`):**
- Nếu **đạt đủ 4 tiêu chí trên**, nhóm tiến hành Bước 5 (lập mô hình đơn giản, có giải thích được, tách train/test theo thời gian hoặc nhóm, báo cáo metric sai số minh bạch).
- Nếu **không đạt bất kỳ tiêu chí nào**, Bước 5 được đánh dấu chính thức là **`SKIPPED / NOT FEASIBLE`** kèm biên bản giải trình trong `docs/methodology.md` và báo cáo cuối kỳ; nhóm tập trung chiều sâu vào **Bước 4 (EDA & kiểm định thống kê mô tả/so sánh)**, **Bước 6 (Trực quan hóa)** và **Bước 7 (Báo cáo nghiên cứu)**.

---

## 7. Tiêu chí chốt phạm vi & Ký xác nhận 5 thành viên (`PENDING_APPROVAL`)

### 7.1. Danh sách kiểm tra chốt phạm vi (Approval Checklist)

Để chuyển nhiệm vụ **T01** từ `IN_PROGRESS` sang `DONE`, 5 thành viên (M1–M5) cần thống nhất và xác nhận các nội dung đang gắn nhãn `PENDING_APPROVAL`:
- [ ] (`PENDING_APPROVAL`) Giai đoạn nghiên cứu `2015–2026`.
- [ ] (`PENDING_APPROVAL`) Phạm vi địa lý (Toàn cầu + góc nhìn Việt Nam/Đông Nam Á khi đủ bằng chứng).
- [ ] (`PENDING_APPROVAL`) Tiêu chí chọn lọc và loại trừ (Inclusion / Exclusion Criteria), bao gồm loại trừ quân sự/giải trí.
- [ ] (`PENDING_APPROVAL`) 4 nhóm ứng dụng chuẩn (`cargo`, `traffic`, `surveying`, `rescue`).
- [ ] (`PENDING_APPROVAL`) 7 câu hỏi nghiên cứu (RQ1–RQ7) và bảng ánh xạ phân công cho M2, M3, M4, Toàn nhóm.
- [ ] (`PENDING_APPROVAL`) Quy ước tách biệt 6 đơn vị phân tích và 3 dataset độc lập.
- [ ] (`PENDING_APPROVAL`) Cổng kiểm định khả thi cho Bước 5 (Predictive Modeling Gate) và quy tắc fallback.

### 7.2. Bảng ký xác nhận chính thức của nhóm (Formal 5-Member Sign-off)

| Mã thành viên | Vai trò trong dự án | Phạm vi xác nhận | Trạng thái phê duyệt | Ngày xác nhận |
|---|---|---|---|---|
| **M1** — Lê Hoàng Duy Minh | Team Leader & Data Engineer | Toàn bộ khung phạm vi T01, kiến trúc 3 dataset, cổng kiểm định Bước 5 | `PENDING_APPROVAL` | *Chưa xác nhận* |
| **M2** | Drone Application Data Analyst | Phạm vi `applications`, 4 nhóm ứng dụng, RQ1–RQ3 | `PENDING_APPROVAL` | *Chưa xác nhận* |
| **M3** | Drone Performance Data Analyst | Phạm vi `performance`, tách biệt `measurement_type`, RQ4–RQ5 | `PENDING_APPROVAL` | *Chưa xác nhận* |
| **M4** | Market & Vietnam Context Analyst | Phạm vi `market`, tách `is_forecast`, RQ6–RQ7 (bối cảnh VN/SEA) | `PENDING_APPROVAL` | *Chưa xác nhận* |
| **M5** | Dashboard & Visualization Developer | Phạm vi hiển thị dữ liệu, tách biệt đơn vị phân tích & lịch sử/dự báo trên Dashboard | `PENDING_APPROVAL` | *Chưa xác nhận* |
