set shell := ["bash", "-cu"]
set windows-shell := ["pwsh", "-NoLogo", "-Command"]

# 顯示所有可用指令
default:
    @just --list

# 同步 uv 虛擬環境與相依套件
sync:
    uv sync

# 執行全部測試（Question 1 + Question 2）
test *args:
    uv run pytest Question_1/test_API.py Question_2/Question_2.py {{args}}

# 執行 Question 1：輪行臺北 API 自動化測試
test-q1 *args:
    uv run pytest Question_1/test_API.py {{args}}

# 執行 Question 2：SQLite SQL 查詢驗證測試
test-q2 *args:
    uv run pytest Question_2/Question_2.py {{args}}

# 產生 Allure 測試報告
report-gen:
    allure generate allure-results -o allure-report --clean

# 開啟 Allure 測試報告
report-open:
    allure open allure-report

# 產生並開啟 Allure 測試報告
report: report-gen report-open

# 使用 Ruff 檢查程式碼品質
lint:
    uv run ruff check Question_1 Question_2

# 使用 Ruff 格式化程式碼
format:
    uv run ruff format Question_1 Question_2

# 清除測試產物與快取目錄
clean:
    uv run python -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in map(pathlib.Path, ['allure-results', 'allure-report', 'logs', '.pytest_cache', '.ruff_cache'])]"
