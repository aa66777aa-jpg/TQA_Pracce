# AGENTS.md

本文件提供給在此專案中協作的 AI Coding Agents 作為操作與開發規範。

## 專案概覽

本專案為 QA Software Engineer in Test（TQA Practice）實作練習，使用 `uv` 管理 Python 環境，以 `pytest` + `allure-pytest` 執行自動化測試，並透過 `justfile` 提供標準化任務指令。詳細需求規格請見 `spec.md`。

## 環境與工具規則

- **套件管理**：一律使用 `uv`（`uv sync`、`uv add`、`uv run ...`），不要使用全域 `pip` 或直接呼叫系統 `python`。
- **任務指令**：優先使用 `justfile` 定義的指令，並一律在**專案根目錄**執行，確保 `pytest.ini`、`logs/test.log` 與 `allure-results/` 路徑一致（`Question_2/Question_2.py` 已改用 `Path(__file__).resolve().parent / 'Question_2.db'` 支援跨平台執行）。
- **Python 版本**：以 `.python-version` 與 `pyproject.toml`（`requires-python = ">=3.10"`）為準。

## 常用指令

| 指令 | 說明 |
| --- | --- |
| `just sync` / `uv sync` | 建立或更新 `.venv` 並同步 `uv.lock` |
| `just test` | 執行 Question 1 與 Question 2 全部測試 |
| `just test-q1` | 執行 `Question_1/test_API.py`（需對外連線至 `wheelroute.gov.taipei`） |
| `just test-q2` | 執行 `Question_2/Question_2.py`（本機 SQLite，可離線執行） |
| `just report-gen` | 產生 Allure HTML 報告至 `allure-report/` |
| `just lint` | 以 `ruff` 檢查程式碼風格與潛在問題 |
| `just clean` | 清除 `allure-results/`、`allure-report/`、`logs/` 與快取 |

## 開發與測試慣例

1. **`pytest.ini` 設定**：
   - 已設定 `pythonpath = . Question_1`，讓 `Question_1/test_API.py` 在根目錄執行時能正確匯入 `Modules`。
   - `addopts` 預設啟用 `--alluredir allure-results --clean-alluredir` 與即時日誌輸出（寫入 `./logs/test.log`）。
2. **Question 1（API 測試）**：
   - 依賴外部公開 API `https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get/{facilitytype}`，無網路環境下執行將會逾時或連線失敗。
   - 新增設施類別測試時，請於 `Question_1/test_API.py` 的 `@pytest.mark.parametrize` 擴充，並在 `Question_1/Modules.py` 維持一致的欄位型態斷言與 Allure JSON 附件記錄。
3. **Question 2（SQL 驗證）**：
   - 使用 `Question_2/Question_2.db` 進行查詢測試；**請勿修改或破壞既有資料表結構與測試資料**。
   - 若調整 SQL 語句，需同步確認 `spec.md` 與 `Question_2/Question_2_Ans.docx` 的一致性。
4. **檔案與產物保護**：
   - 請勿將 `.venv/`、`allure-results/`、`allure-report/`、`logs/`、`.pytest_cache/` 等產物納入版本控制（已列於 `.gitignore`）。
   - 請勿刪除或覆寫原始題目 PDF（`軟體測試開發工程師 QA Software Engineer in Test_實作題_V2.pdf`）。
