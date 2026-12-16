# Hướng Dẫn Đóng Góp (Contributing Guide)

Cảm ơn các thành viên nhóm **P05 — Drone Analytics** đã đóng góp cho dự án.

## Nguyên tắc chung
1. Đọc kỹ [Phạm vi nghiên cứu](docs/research_scope.md), [Từ điển dữ liệu](docs/data_dictionary.md) và [Quy trình Git](docs/git_workflow.md) trước khi bắt đầu.
2. Làm việc trên nhánh riêng theo vai trò (`feature/m1-data-engineering`, `feature/m2-applications`, `feature/m3-performance`, `feature/m4-market`, `feature/m5-dashboard`).
3. **Không bịa đặt dữ liệu, thống kê, trích dẫn hay URL nguồn.**
4. **Không trộn lẫn dữ liệu mẫu kiểm thử (`data/sample/`) với dữ liệu nghiên cứu thật (`data/raw/`, `data/processed/`).**
5. **Không commit thông tin bí mật (`.env`, API keys, mật khẩu).**
6. Tuân thủ chuẩn mã nguồn Python PEP 8, có type hints, docstrings và chạy kiểm thử trước khi mở Pull Request:

```bash
python -m pytest -v
```

## Báo lỗi & Đề xuất
Sử dụng các mẫu Issue có sẵn trong `.github/ISSUE_TEMPLATE/`:
- `data_collection.md`: Theo dõi thu thập dữ liệu.
- `data_quality.md`: Báo lỗi chất lượng dữ liệu.
- `feature_request.md`: Đề xuất tính năng mới.
- `bug_report.md`: Báo lỗi kỹ thuật.
