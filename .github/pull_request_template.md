## Mô tả thay đổi (Summary)
<!-- Mô tả ngắn gọn nội dung PR này thực hiện -->

## Liên kết Issue / Nhiệm vụ
- Task ID (VD: T01, T02, T09...):
- Related Issue: #

## Loại thay đổi
- [ ] `feat`: Tính năng / phân tích / trang dashboard mới
- [ ] `data`: Nộp hoặc cập nhật dữ liệu trong `data/raw/`
- [ ] `fix`: Sửa lỗi code hoặc dữ liệu
- [ ] `docs`: Cập nhật tài liệu
- [ ] `test`: Bổ sung hoặc cập nhật kiểm thử

## Checklist trước khi gửi Review
- [ ] Không sửa/ghi đè file thuộc phạm vi của thành viên khác ngoài thỏa thuận.
- [ ] Không commit `.env`, API key, hay thông tin cá nhân nhạy cảm.
- [ ] Không trộn dữ liệu mẫu (`data/sample/`) vào dữ liệu nghiên cứu thật (`data/raw/`, `data/processed/`).
- [ ] Đã chạy `python -m pytest -v` và tất cả test đều PASS.
- [ ] (Nếu nộp dữ liệu) Đã chạy `python -m src.pipeline` và kiểm tra báo cáo chất lượng tại `reports/quality/`.
