# Quy Trình Git & GitHub (Git Workflow)

> **Dự án:** P05 — Drone Analytics  
> **Repository:** https://github.com/dmins06/Drone-Analytics  
> **Lưu ý:** Không tự ý tạo nhánh remote hay push lên `main` khi chưa được phê duyệt.

---

## 1. Cấu trúc nhánh đề xuất (Proposed Branches)

| Nhánh | Mục đích | Quyền merge |
|---|---|---|
| `main` | Bản ổn định sẵn sàng cho báo cáo & demo cuối kỳ | Chỉ nhận PR từ `develop` sau khi M1 kiểm duyệt và CI pass |
| `develop` | Nhánh tích hợp chung của cả 5 thành viên | Nhận PR từ các nhánh `feature/*` sau khi có ít nhất 1 review |
| `feature/m1-data-engineering` | M1 — Kiến trúc dự án, ETL, Pandera schema, QA, tài liệu chung | M1 tạo PR vào `develop` |
| `feature/m2-applications` | M2 — Thu thập `data/raw/applications.csv` và notebook phân tích ứng dụng | M2 tạo PR vào `develop` |
| `feature/m3-performance` | M3 — Thu thập `data/raw/performance.csv` và notebook phân tích hiệu năng | M3 tạo PR vào `develop` |
| `feature/m4-market` | M4 — Thu thập `data/raw/market.csv` và notebook phân tích thị trường | M4 tạo PR vào `develop` |
| `feature/m5-dashboard` | M5 — Phát triển các trang Streamlit Dashboard trong `pages/` và app chính | M5 tạo PR vào `develop` |

---

## 2. Quy ước đặt tên nhánh & Conventional Commits

### Quy ước tên nhánh phụ (nếu cần tách nhỏ việc)
- Tính năng mới: `feature/m<số>-<mô-tả-ngắn>` (ví dụ: `feature/m2-applications-cleaning-fix`)
- Sửa lỗi: `fix/<mô-tả-ngắn>` (ví dụ: `fix/market-cagr-validation`)
- Tài liệu: `docs/<mô-tả-ngắn>` (ví dụ: `docs/vietnam-policy-notes`)

### Quy ước Conventional Commits
Định dạng: `<type>(<scope>): <mô tả ngắn gọn>`

| Type | Khi nào dùng | Ví dụ |
|---|---|---|
| `feat` | Thêm tính năng, notebook mới, trang dashboard mới | `feat(pipeline): add unit conversion for performance metrics` |
| `fix` | Sửa lỗi code hoặc sửa bản ghi dữ liệu lỗi | `fix(validation): reject missing currency when operating_cost is set` |
| `data` | Nộp hoặc cập nhật tập dữ liệu thô (`data/raw/`) | `data(applications): add 45 verified projects from 2018-2025` |
| `docs` | Cập nhật tài liệu Markdown, README, data dictionary | `docs(scope): update research questions after team review` |
| `test` | Thêm hoặc cập nhật unit/integration tests | `test(market): add forecast base year validation cases` |
| `chore` | Cập nhật dependencies, CI, cấu hình GitHub | `chore(ci): configure pytest workflow for Python 3.11+` |

---

## 3. Quy định Pull Request & Code Review

1. **Không commit trực tiếp lên `main` hoặc `develop`.**
2. Mỗi Pull Request phải điền đầy đủ mẫu `.github/pull_request_template.md`.
3. **CI bắt buộc xanh (`pytest` pass)** trước khi merge.
4. **Quy tắc review:**
   - PR của M2, M3, M4, M5 cần **M1** (hoặc 1 thành viên khác + M1 đối với dữ liệu) duyệt trước khi merge.
   - Không ghi đè file thuộc phạm vi phụ trách của thành viên khác.
   - Không commit file `.env`, khóa API, dữ liệu nhạy cảm, hay file tạm `.ipynb_checkpoints/`.

---

## 4. Xử lý xung đột (Conflict Resolution)

```bash
# 1. Cập nhật nhánh develop mới nhất
git checkout develop
git pull origin develop

# 2. Chuyển về nhánh làm việc và merge develop vào nhánh của bạn
git checkout feature/m2-applications
git merge develop

# 3. Giải quyết conflict trong các file bị đánh dấu, chạy lại test
python -m pytest -v

# 4. Commit kết quả giải quyết conflict
git add .
git commit -m "chore: resolve merge conflicts with develop"
```

---

## 5. Quy trình nộp tập dữ liệu (Dataset Submission Procedure)

1. Lấy đúng template từ `data/templates/<dataset>_template.csv`.
2. Điền dữ liệu thật có kiểm chứng nguồn và lưu vào `data/raw/<dataset>.csv` (M2: `applications.csv`, M3: `performance.csv`, M4: `market.csv`).
3. Chạy kiểm thử pipeline cục bộ:
   ```bash
   python -m src.pipeline --input-dir data/raw --output-dir data/processed
   ```
4. Kiểm tra `reports/quality/<dataset>_quality_report.md` và sửa các dòng lỗi trong `data/interim/rejected_<dataset>.csv` (nếu có).
5. Commit **chỉ file `data/raw/<dataset>.csv`** (và notebook của bạn nếu liên quan) trên nhánh `feature/m<số>-*`, sau đó mở Pull Request vào `develop`. M1 sẽ review chất lượng và chạy pipeline tạo bản chính thức trong `data/processed/`.
