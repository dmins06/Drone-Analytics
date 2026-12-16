---
name: Data Collection Task
about: Theo dõi tiến độ thu thập dữ liệu cho M2, M3 hoặc M4
title: "[DATA] <Dataset> - <Mô tả phạm vi thu thập>"
labels: data-collection
assignees: ""
---

## Thông tin thu thập
- **Thành viên phụ trách:** (M2 / M3 / M4)
- **Dataset mục tiêu:** (`applications.csv` / `performance.csv` / `market.csv`)
- **Template sử dụng:** `data/templates/...`
- **Số bản ghi dự kiến:**

## Nguồn dữ liệu dự kiến
- Nguồn 1 (kèm URL chính thức):
- Nguồn 2 (kèm URL chính thức):

## Tiêu chí hoàn thành
- [ ] Mọi dòng đều có đầy đủ `source_name`, `source_url`, `source_type`, `accessed_at`.
- [ ] Không có số liệu bịa đặt; giá trị thiếu được để trống (không điền `0`).
- [ ] Đã kiểm tra bằng `python -m src.pipeline` và xử lý các bản ghi bị từ chối.
