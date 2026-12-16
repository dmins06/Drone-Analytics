# Tiến Độ Nhiệm Vụ (Task Progress — P05 Drone Analytics)

> **Cập nhật lần cuối:** 2026-12-16  
> **Người quản lý:** M1 — Lê Hoàng Duy Minh (Lead Orchestrator & Data Engineer)  
> **Quy ước trạng thái bắt buộc:**
> - `NOT_STARTED`: Chưa bắt đầu
> - `IN_PROGRESS`: Đang thực hiện
> - `IMPLEMENTED`: Đã hoàn thành phần hạ tầng/mã nguồn/tài liệu kỹ thuật, nhưng **chưa** hoàn thành phần nghiên cứu thực tế hoặc chưa nghiệm thu cuối
> - `BLOCKED`: Đang bị chặn bởi phụ thuộc bên ngoài (phê duyệt nhóm, dữ liệu thật từ M2–M4, dashboard M5...)
> - `DONE`: Hoàn thành thực sự cả về kỹ thuật lẫn nghiệm thu nghiên cứu
> - `PENDING_APPROVAL`: Quyết định/phạm vi đang chờ nhóm (M1–M5) hoặc người dùng phê duyệt

---

## 1. Bảng tiến độ theo Vòng đời Khoa học Dữ liệu 7 bước & Mã nhiệm vụ (T01–T17)

| Bước vòng đời | Giai đoạn | Mã nhiệm vụ gốc (M1) & Vai trò liên quan | Hạ tầng kỹ thuật (Infrastructure) | Trạng thái nghiên cứu (Task Status) | Phụ thuộc / Ghi chú |
|---|---|---|---|---|---|
| **Bước 1** | **Research Scope Definition** | **`T01`** (M1 đề xuất; M1–M5 phê duyệt) | `IMPLEMENTED` (`docs/research_scope.md`, `docs/methodology.md`) | **`IN_PROGRESS`** (`PENDING_APPROVAL`) | Đã hoàn thiện đầy đủ bối cảnh, tiêu chí chọn lọc/loại trừ, RQ1–RQ7, cổng Bước 5; **không đánh dấu `DONE` vì cần cả nhóm M1–M5 phê duyệt**. |
| **Bước 2** | **Data Collection** | **`T02`** (M1 thiết kế khung dữ liệu) + **M2, M3, M4** thu thập dữ liệu thật | `IMPLEMENTED` (`docs/data_dictionary.md`, `docs/data_sources.md`, `docs/data_collection_guide.md`, `src/schemas.py`, `data/templates/*.csv`) | **`IMPLEMENTED`** *(phần T02 của M1)* / **`NOT_STARTED`** *(phần thu thập của M2–M4)* | Chờ chốt `T01` và chờ M2, M3, M4 nộp `data/raw/applications.csv`, `performance.csv`, `market.csv`. |
| **Bước 3** | **Data Cleaning & Validation** | **`T09`** + QA dữ liệu tự động (M1) | `IMPLEMENTED` (`src/*.py`, `tests/*.py`, smoke test `--sample` đạt) | **`BLOCKED`** | Pipeline sẵn sàng, nhưng bị chặn do chưa có dữ liệu thật từ M2, M3, M4 trong `data/raw/`. |
| **Bước 4** | **Exploratory Data Analysis (EDA)** | **M2, M3, M4** (phân tích trong `notebooks/`) | `IMPLEMENTED` (`notebooks/.gitkeep`, hướng dẫn bàn giao `docs/team_handover.md`) | **`NOT_STARTED`** | Phụ thuộc đầu ra sạch `data/processed/*.csv` từ Bước 3. |
| **Bước 5** | **Predictive Modeling** | **Toàn nhóm** đánh giá theo Cổng kiểm định khả thi (*Conditional Gate*) | `IMPLEMENTED` (4 tiêu chí Gate & fallback rule trong `docs/research_scope.md`) | **`NOT_STARTED`** (`PENDING_APPROVAL` cho tiêu chí Gate) | Chỉ kích hoạt nếu dữ liệu thật sau Bước 3 & 4 đạt ngưỡng thống kê; nếu không sẽ ghi nhận `SKIPPED / NOT FEASIBLE`. |
| **Bước 6** | **Data Visualization** | **`T15`** (M1 kiểm định QA) + **M5** (Streamlit Dashboard trong `pages/`) | `IMPLEMENTED` (`pages/.gitkeep`, `data/sample/*.csv`, hợp đồng schema trong `docs/team_handover.md`) | **`BLOCKED`** | QA tự động cho dữ liệu đã có; `T15` cho Dashboard bị chặn vì chưa có ứng dụng Streamlit tích hợp của M5 và dữ liệu thật. |
| **Bước 7** | **Research Report** | **`T16`** (M1 điều phối báo cáo) & **`T17`** (M1 GitHub & hỗ trợ demo) | `IMPLEMENTED` (`README.md`, `docs/git_workflow.md`, `.github/`, `CI`) | **`BLOCKED`** (`T16`) / **`IN_PROGRESS`** (`T17`) | `T16` bị chặn chờ kết quả nghiên cứu từ Bước 4–6; `T17` đã xong hạ tầng GitHub/CI, chờ sản phẩm tích hợp cuối kỳ để demo & merge `main`. |

*(Ghi chú phân công gốc: Các mã nhiệm vụ trung gian `T03`–`T08` và `T10`–`T14` thuộc phạm vi triển khai của M2, M3, M4, M5 theo bảng phân công Google Sheets; M1 không tự ý làm thay và không bịa đặt tiêu đề chi tiết ngoài những phần đã xác minh.)*

---

## 2. Chi tiết nhiệm vụ của M1 & Các hạng mục hạ tầng (M1 Subtasks)

| Mã | Hạng mục công việc | Bước vòng đời | Trạng thái | Sản phẩm / Bằng chứng | Điều kiện chuyển sang `DONE` |
|---|---|---|---|---|---|
| **M1-INFRA-01** | Khởi tạo cấu trúc thư mục, `.gitignore`, `.env.example`, `requirements*.txt` | Nền tảng | `DONE` | Cây thư mục đầy đủ + `.gitkeep` + `.venv` hoạt động | Đã hoàn tất và xác minh. |
| **T01** | Xác định phạm vi nghiên cứu (`research_scope.md`) | Bước 1 | `IN_PROGRESS` (`PENDING_APPROVAL`) | [docs/research_scope.md](docs/research_scope.md) | Được 5 thành viên M1–M5 rà soát và ký xác nhận. |
| **M1-INFRA-02** | Đánh giá khả thi nguồn dữ liệu & hướng dẫn thu thập | Bước 2 | `DONE` | [docs/data_sources.md](docs/data_sources.md), [docs/data_collection_guide.md](docs/data_collection_guide.md) | Đã xác minh 10 cổng nguồn chính thống và gắn nhãn rõ nguồn ứng viên. |
| **T02** | Từ điển dữ liệu, Pandera schemas & CSV templates | Bước 2 | `IMPLEMENTED` | [docs/data_dictionary.md](docs/data_dictionary.md), [src/schemas.py](src/schemas.py), `data/templates/*.csv` | Được nhóm thống nhất sử dụng trong Bước 2 thu thập dữ liệu thật. |
| **M1-INFRA-03** | Bộ dữ liệu mẫu tổng hợp `SYNTHETIC` tách biệt | Bước 2 / 6 | `DONE` | `data/sample/*.csv`, `data/sample/README.md` | Đã kiểm định rõ nhãn `SYNTHETIC`, 0 trộn lẫn với `data/processed/`. |
| **T09** | Làm sạch, chuẩn hóa, chuyển đổi & tích hợp dữ liệu (`src/pipeline.py`) | Bước 3 | `BLOCKED` | `src/*.py` đã sẵn sàng & chạy pass trên `--sample` | Nhận được `data/raw/*.csv` thật từ M2, M3, M4 và chạy tạo `data/processed/*.csv`. |
| **M1-INFRA-04** | Hệ thống kiểm định & báo cáo chất lượng tự động (JSON & MD) | Bước 3 | `DONE` | [src/validation.py](src/validation.py), [src/quality_report.py](src/quality_report.py) | Đã chạy thử tạo báo cáo JSON/Markdown đầy đủ. |
| **M1-INFRA-05** | Bộ kiểm thử tự động `pytest` & `ruff` linter | Bước 3 / QA | `DONE` | `tests/test_*.py` (29 test cases pass, ruff 0 lỗi) | Tất cả test pass trên môi trường `.venv`. |
| **T15** | Kiểm định chất lượng dữ liệu & Dashboard tích hợp | Bước 6 | `BLOCKED` | QA dữ liệu đã có; hợp đồng M5 đã bàn giao | Nhận được các trang Streamlit từ M5 và kiểm định trên `data/processed/*.csv` thật. |
| **T16** | Điều phối tổng hợp báo cáo nghiên cứu | Bước 7 | `BLOCKED` | Khung phương pháp luận [docs/methodology.md](docs/methodology.md) | Có đầy đủ phát hiện nghiên cứu thật từ M2, M3, M4, M5. |
| **T17** | Hạ tầng GitHub, CI & hỗ trợ demo cuối kỳ | Bước 7 | `IN_PROGRESS` | `docs/git_workflow.md`, `.github/`, `README.md`, `docs/team_handover.md` | Được phép push lên GitHub, tích hợp nhánh `feature/*` và hoàn tất demo cuối kỳ. |

---

## 3. Nhật ký thay đổi tiến độ gần nhất

- **2026-12-15:** Khởi tạo cấu trúc repository, cài `.venv`, thiết kế `src/` ETL + Pandera schemas, tạo 3 templates + 3 sample CSVs, viết `docs/data_dictionary.md`, `docs/data_sources.md`, `docs/data_collection_guide.md`, `docs/git_workflow.md`, `.github/` templates & CI, pass 15 tests ban đầu.
- **2026-12-16 (Điều phối đa Agent):**
  - **Research Agent:** Kiểm toán Bước 1 (`docs/research_scope.md`), bổ sung tiêu chí chọn lọc/loại trừ, ánh xạ RQ1–RQ7, Cổng kiểm định Bước 5, bảng ký xác nhận `PENDING_APPROVAL`; tái cấu trúc `docs/methodology.md` theo vòng đời 7 bước.
  - **Documentation Agent:** Tạo `docs/team_handover.md` (chi tiết M2–M5) và `README.md` (kèm Mermaid pipeline).
  - **QA Agent:** Tạo `tests/test_schema_doc_consistency.py` (14 test kiểm tra nhất quán chéo template/sample/data dictionary/`data/processed/`), nâng tổng số kiểm thử lên **29/29 passed**.
  - **Orchestrator:** Tích hợp kết quả, cập nhật `.gitignore`, tạo `PROJECT_CONTEXT.md`, `TASK_PROGRESS.md` và `checkpoints/orchestrator.md`.
