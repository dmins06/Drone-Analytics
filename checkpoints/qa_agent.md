# Checkpoint — QA Agent (Drone Analytics P05)

## 1. Tệp đã tạo / chỉnh sửa
- Đã tạo mới: [`tests/test_schema_doc_consistency.py`](../tests/test_schema_doc_consistency.py)
- Đã tạo mới: [`checkpoints/qa_agent.md`](qa_agent.md)
- Không chỉnh sửa bất kỳ tệp nào ngoài phạm vi phân công (`PROJECT_CONTEXT.md`, `TASK_PROGRESS.md`, `src/*`, `docs/*`, `data/*`, các tệp `tests/test_*.py` hiện có đều được giữ nguyên).

---

## 2. Kết quả kiểm toán tính nhất quán chéo (Cross-Artifact Consistency Audit)

### 2.1. `src/config.py` và `src/schemas.py`
- `DATASET_NAMES` (`applications`, `performance`, `market`) và `PRIMARY_KEYS` (`project_id`, `measurement_id`, `market_record_id`) khớp hoàn toàn giữa `src/config.py` và `src/schemas.py`.
- `EXPECTED_COLUMNS` và `get_expected_columns(dataset_name)` định nghĩa đầy đủ 18 cột cho `applications`, 19 cột cho `performance`, và 19 cột cho `market`.

### 2.2. `data/templates/*_template.csv`
- `applications_template.csv`: Header khớp chính xác thứ tự 18 cột của `get_expected_columns("applications")`; có **0 dòng dữ liệu**.
- `performance_template.csv`: Header khớp chính xác thứ tự 19 cột của `get_expected_columns("performance")`; có **0 dòng dữ liệu**.
- `market_template.csv`: Header khớp chính xác thứ tự 19 cột của `get_expected_columns("market")`; có **0 dòng dữ liệu**.

### 2.3. `data/sample/*_sample.csv`
- `applications_sample.csv` (5 dòng), `performance_sample.csv` (5 dòng), `market_sample.csv` (5 dòng):
  - Tất cả header khớp chính xác thứ tự cột của `get_expected_columns(dataset_name)`.
  - Toàn bộ 15 dòng mẫu đều được gắn nhãn tổng hợp rõ ràng: `source_type == "synthetic_test"`, cột `notes` chứa `"SYNTHETIC"`, và khóa chính (`project_id`, `measurement_id`, `market_record_id`) bắt đầu bằng `"SYNTH-"`.

### 2.4. `docs/data_dictionary.md`
- Toàn bộ tên cột trong `EXPECTED_COLUMNS` của cả 3 tập dữ liệu (`applications`, `performance`, `market`) đều được tài liệu hóa trong dấu backtick (`` `column_name` ``).
- Toàn bộ các hằng số phân loại chuẩn (`APPLICATION_TYPES`, `PROJECT_STATUSES`, `MEASUREMENT_TYPES`, `GROWTH_TYPES`) đều được tài liệu hóa đầy đủ trong `docs/data_dictionary.md`.
- **Ghi chú nhỏ về sự khác biệt diễn đạt tài liệu (không ảnh hưởng test bắt buộc, không tự ý sửa `docs/`):**
  1. Ở dòng 98 (`market.currency`), `docs/data_dictionary.md` ghi *"hoặc `COUNT` nếu `value_unit` là `units` (số lượng drone)"*, trong khi `VALUE_UNITS` tại `src/config.py` dùng các giá trị chuẩn `"unit"`, `"count"`, `"thousands_of_units"` (không có `"units"`).
  2. Ở dòng 70 (`performance.currency`), `docs/data_dictionary.md` ghi `Regex ^[A-Z]{3}$`, trong khi `src/schemas.py` áp dụng `ISO_CURRENCY_REGEX = r"^([A-Z]{3}|COUNT)$"` cho cả `performance` và `market`.

### 2.5. `data/processed/`
- Thư mục `data/processed/` hiện chỉ chứa duy nhất `.gitkeep`.
- Không có bất kỳ tệp `.csv` nào chứa dữ liệu tổng hợp (`SYNTH-` hoặc `synthetic_test`) hay đầu ra chưa được phê duyệt.

---

## 3. Kết quả chạy kiểm thử và linter (Verification Results)

### 3.1. Pytest
Lệnh: `.venv/bin/python -m pytest tests/test_schema_doc_consistency.py -v`

```text
============================= test session starts ==============================
platform linux -- Python 3.13.15, pytest-9.2.0, pluggy-1.7.0 -- /home/dmin/Drone-Analytics/.venv/bin/python
cachedir: .pytest_cache
rootdir: /home/dmin/Drone-Analytics
plugins: typeguard-4.7.0
collecting ... 
collecting 14 items                                                            
collected 14 items                                                             

tests/test_schema_doc_consistency.py::test_templates_match_expected_columns_and_have_zero_rows[applications] PASSED [  7%]
tests/test_schema_doc_consistency.py::test_templates_match_expected_columns_and_have_zero_rows[performance] PASSED [ 14%]
tests/test_schema_doc_consistency.py::test_templates_match_expected_columns_and_have_zero_rows[market] PASSED [ 21%]
tests/test_schema_doc_consistency.py::test_sample_csvs_match_expected_columns_and_synthetic_labels[applications] PASSED [ 28%]
tests/test_schema_doc_consistency.py::test_sample_csvs_match_expected_columns_and_synthetic_labels[performance] PASSED [ 35%]
tests/test_schema_doc_consistency.py::test_sample_csvs_match_expected_columns_and_synthetic_labels[market] PASSED [ 42%]
tests/test_schema_doc_consistency.py::test_expected_columns_documented_in_data_dictionary[applications] PASSED [ 50%]
tests/test_schema_doc_consistency.py::test_expected_columns_documented_in_data_dictionary[performance] PASSED [ 57%]
tests/test_schema_doc_consistency.py::test_expected_columns_documented_in_data_dictionary[market] PASSED [ 64%]
tests/test_schema_doc_consistency.py::test_canonical_categorical_constants_documented_in_data_dictionary[APPLICATION_TYPES-allowed_values0] PASSED [ 71%]
tests/test_schema_doc_consistency.py::test_canonical_categorical_constants_documented_in_data_dictionary[PROJECT_STATUSES-allowed_values1] PASSED [ 78%]
tests/test_schema_doc_consistency.py::test_canonical_categorical_constants_documented_in_data_dictionary[MEASUREMENT_TYPES-allowed_values2] PASSED [ 85%]
tests/test_schema_doc_consistency.py::test_canonical_categorical_constants_documented_in_data_dictionary[GROWTH_TYPES-allowed_values3] PASSED [ 92%]
tests/test_schema_doc_consistency.py::test_processed_dir_contains_no_synthetic_or_unapproved_outputs PASSED [100%]

============================== 14 passed in 1.03s ==============================
```

### 3.2. Ruff
Lệnh: `.venv/bin/ruff check tests/test_schema_doc_consistency.py`

```text
All checks passed!
```

---

## 4. Trạng thái & Hành động tiếp theo
- **PENDING_APPROVAL:** None (không có quyết định chờ phê duyệt từ phía QA Agent; chỉ lưu ý 2 điểm diễn đạt nhỏ ở mục 2.4 để Data Engineer/Docs owner cân nhắc đồng bộ nếu cần).
- **Dependencies:** Phụ thuộc cấu trúc từ `src/config.py`, `src/schemas.py`, `docs/data_dictionary.md`, `data/templates/`, `data/sample/`, `data/processed/`.
- **Blockers / Errors:** None.
- **Next Recommended Actions:**
  1. Chạy toàn bộ test suite (`pytest`) để xác nhận tích hợp cùng các bộ test khác trong `tests/`.
  2. Nếu Data Engineer đồng ý, cập nhật diễn đạt nhỏ trong `docs/data_dictionary.md` (`units` -> `unit`/`count`, và ghi chú `ISO_CURRENCY_REGEX` cho `performance.currency`).
  3. Khi pipeline chạy với dữ liệu thực tế được phê duyệt và xuất file ra `data/processed/`, cập nhật `test_processed_dir_contains_no_synthetic_or_unapproved_outputs` nếu cần phân biệt danh sách file đầu ra hợp lệ đã phê duyệt (vẫn giữ kiểm tra không chứa `SYNTH-` / `synthetic_test`).
