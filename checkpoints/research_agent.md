# Checkpoint — Research Agent (Drone Analytics P05)

> **Cập nhật:** 2026-12-16  
> **Vai trò:** Research Agent (Bước 1 — Phạm vi nghiên cứu & Phương pháp luận vòng đời 7 bước)  
> **Trạng thái tổng thể:** `COMPLETED_INFRASTRUCTURE_DOCUMENTS` (Bước 1 đang chờ 5 thành viên ký xác nhận `PENDING_APPROVAL`)

---

## 1. Tệp thuộc quyền sở hữu đã hoàn thành / cập nhật

1. [docs/research_scope.md](../docs/research_scope.md) — Đã kiểm tra (audit) và hoàn thiện đầy đủ các thành phần Bước 1 (`T01`).
2. [docs/methodology.md](../docs/methodology.md) — Đã tổ chức lại xoay quanh vòng đời Khoa học Dữ liệu 7 bước, ánh xạ mã nhiệm vụ (`T01`, `T02`, `T09`, `T15`, `T16`, `T17` và vai trò M2–M5), bổ sung ranh giới *Sẵn sàng hạ tầng* vs *Hoàn thành nghiên cứu thực tế*, và bảo toàn toàn bộ quy tắc phương pháp luận cùng sơ đồ Mermaid ETL hiện có.
3. [checkpoints/research_agent.md](research_agent.md) — File checkpoint trạng thái hiện tại.

*(Không chỉnh sửa bất kỳ tệp nào ngoài 3 tệp được phân công nêu trên.)*

---

## 2. Tóm tắt kiểm tra Bước 1 (Step 1 Audit Summary)

### Nội dung hợp lệ đã có sẵn (đã bảo toàn nguyên vẹn)
- Mục tiêu nghiên cứu phục vụ 3 nhánh độc lập (`M2` Applications, `M3` Performance, `M4` Market).
- Đề xuất phạm vi ban đầu (`2015–2026`, Toàn cầu + góc nhìn VN/SEA khi đủ bằng chứng, loại trừ quân sự/giải trí/nghệ thuật ánh sáng/nông nghiệp không gắn vận tải) kèm lưu ý chống suy diễn số liệu Việt Nam.
- 4 nhóm ứng dụng chuẩn (`cargo`, `traffic`, `surveying`, `rescue`).
- 7 câu hỏi nghiên cứu (`RQ1`–`RQ7`).
- 6 đơn vị phân tích tách biệt (`Project`, `Drone model`, `Performance observation`, `Flight`, `Organization`, `Market observation`).
- Danh sách kiểm tra chốt phạm vi (`T01` Approval Checklist).

### Nội dung thiếu đã được bổ sung & hoàn thiện (bằng tiếng Việt)
1. **Bối cảnh vấn đề & lý do học thuật (Problem Statement & Academic Rationale):** Làm rõ 3 sai lệch phương pháp luận phổ biến trong nghiên cứu thứ cấp về drone và mục tiêu provenance-first của P05.
2. **Bảng tiêu chí chọn lọc & loại trừ chi tiết (Inclusion / Exclusion Criteria Table):** Chuẩn hóa theo 6 khía cạnh (lĩnh vực, thời gian, địa lý, chất lượng nguồn, đơn vị phân tích, minh bạch định lượng), gắn nhãn `PENDING_APPROVAL`.
3. **Bảng ánh xạ RQ1–RQ7:** Ánh xạ từng câu hỏi tới Dataset (`applications`/`performance`/`market`), thành viên phụ trách chính (`M2`/`M3`/`M4`/Toàn nhóm), cột/chỉ số trọng tâm theo `docs/data_dictionary.md`, và các bước trong vòng đời 7 bước.
4. **Cổng kiểm định khả thi cho Bước 5 (Step 5 Predictive Modeling Feasibility Gate):** Định nghĩa 4 tiêu chí định lượng & phương pháp luận bắt buộc (cỡ mẫu tối thiểu, tỷ lệ khuyết thiếu `<= 20%`, đồng nhất đơn vị/ngữ cảnh đo & không trộn `is_forecast = True`, độ phủ nguồn & chống data leakage) cùng quy tắc fallback `SKIPPED / NOT FEASIBLE` nếu không đạt, gắn nhãn `PENDING_APPROVAL`.
5. **Bảng ký xác nhận chính thức 5 thành viên (`M1`–`M5`):** Toàn bộ trạng thái được đặt là `PENDING_APPROVAL`.

---

## 3. Các quyết định đang gắn nhãn `PENDING_APPROVAL`

Toàn bộ các quyết định sau trong `docs/research_scope.md` cần nhóm 5 thành viên (`M1`–`M5`) thảo luận và phê duyệt để chốt `T01`:
1. Giai đoạn nghiên cứu `2015–2026`.
2. Phạm vi địa lý (Toàn cầu + Việt Nam/Đông Nam Á khi đủ bằng chứng dữ liệu).
3. Đối tượng trọng tâm (drone dân sự trong giao thông & logistics) và phạm vi loại trừ.
4. Bảng tiêu chí chọn lọc & loại trừ chi tiết (Inclusion / Exclusion Criteria).
5. 4 nhóm ứng dụng chuẩn (`cargo`, `traffic`, `surveying`, `rescue`).
6. 7 câu hỏi nghiên cứu (`RQ1`–`RQ7`) và ma trận ánh xạ phân công (`M2`, `M3`, `M4`, Toàn nhóm).
7. Tiêu chí Cổng kiểm định khả thi Bước 5 (Predictive Modeling Gate) và quy tắc fallback.
8. Bảng ký xác nhận 5 thành viên (`M1`–`M5`).

---

## 4. Phụ thuộc & Rào cản (Dependencies & Blockers)

- **Phụ thuộc chính:** Bước 2 (Thu thập dữ liệu thật bởi M2, M3, M4) chỉ nên chốt phạm vi nguồn cuối cùng sau khi 5 thành viên xác nhận `T01` (`PENDING_APPROVAL` -> `APPROVED`).
- **Rào cản tiềm ẩn (từ `docs/data_sources.md`):**
  - Thiếu dữ liệu định lượng công khai chi tiết riêng cho thị trường drone logistics tại Việt Nam (`Not yet verified`).
  - Dữ liệu chi phí vận hành (`operating_cost`) và doanh thu thị trường (`revenue`/`market_size`) có mức độ khả thi thấp (`Low availability` / paywall), có thể buộc phải sử dụng chỉ số thay thế đã nêu trong `docs/data_sources.md` và kích hoạt quy tắc fallback ở Bước 5 nếu không đủ mẫu đạt chuẩn.

---

## 5. Lỗi phát sinh (Errors Encountered)

- `None`

---

## 6. Hành động khuyến nghị tiếp theo (Next Recommended Actions)

1. Tổ chức rà soát nhanh giữa 5 thành viên (`M1`–`M5`) để phê duyệt các mục `PENDING_APPROVAL` trong [docs/research_scope.md](../docs/research_scope.md) và cập nhật ngày xác nhận vào Bảng 7.2.
2. Sau khi chốt `T01`, **M2, M3, M4** tiến hành Bước 2 (thu thập dữ liệu thật có kiểm chứng nguồn vào `data/raw/` theo `docs/data_collection_guide.md` và `data/templates/`).
3. Sau khi có dữ liệu thật tại `data/raw/`, **M1** chạy pipeline Bước 3 (`T09`) và đánh giá lại Bước 5 dựa trên kết quả báo cáo chất lượng tại `reports/quality/`.
