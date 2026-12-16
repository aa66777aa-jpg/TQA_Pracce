# TQA Practice

[![CI](https://github.com/aa66777aa-jpg/TQA_Pracce/actions/workflows/ci.yml/badge.svg)](https://github.com/aa66777aa-jpg/TQA_Pracce/actions/workflows/ci.yml)

軟體測試開發工程師（QA Software Engineer in Test）實作練習專案，包含：

- **Question 1**：輪行臺北設施開放 API 自動化測試（`pytest` + `requests` + `Allure`）
- **Question 2**：SQL 查詢語句設計與 SQLite 驗證測試（`sqlite3` + `pytest` + `Allure`）

完整需求與驗證規格請參閱 [spec.md](./spec.md)。

---

## 線上版 Allure Report

https://aa66777aa-jpg.github.io/TQA_Pracce/

---

## 環境需求

- [uv](https://docs.astral.sh/uv/)（Python 套件與虛擬環境管理）
- [just](https://github.com/casey/just)（選用，用於執行 `justfile` 快捷指令）
- [Allure CLI](https://allurereport.org/docs/install/)（選用，用於本機產生與檢視 HTML 報告）

---

## 快速開始

### 1. 取得專案並同步虛擬環境

```bash
git clone https://github.com/aa66777aa-jpg/TQA_Pracce.git
cd TQA_Pracce
just sync
# 或直接使用 uv
uv sync
```

### 2. 執行測試

```bash
# 執行全部測試（Question 1 + Question 2）
just test
# 或：uv run pytest Question_1/test_API.py Question_2/Question_2.py

# 僅執行 Question 1（API 自動化測試，需連網）
just test-q1
# 或：uv run pytest Question_1/test_API.py

# 僅執行 Question 2（SQLite 查詢驗證）
just test-q2
# 或：uv run pytest Question_2/Question_2.py
```

### 3. 產生與檢視 Allure 測試報告

```bash
# 產生並自動開啟報告
just report

# 或分步執行
just report-gen   # allure generate allure-results -o allure-report --clean
just report-open  # allure open allure-report
```

### 4. 程式碼檢查與清理

```bash
just lint    # 使用 Ruff 檢查程式碼
just format  # 使用 Ruff 格式化程式碼
just clean   # 清除 allure-results、allure-report、logs 與快取
```

---

## CI/CD（GitHub Actions）

本專案透過 [.github/workflows/ci.yml](./.github/workflows/ci.yml) 在每次 `push` / `pull_request`（或手動 `workflow_dispatch`）時自動執行：

1. **`lint`**：執行 `uv run ruff check Question_1 Question_2` 靜態程式碼檢查。
2. **`test-q2`**：於 `ubuntu-latest` 執行 SQLite SQL 查詢驗證測試。
3. **`test-q1`**：執行輪行臺北 API 正向／負向自動化測試（可在手動觸發時選擇是否跳過）。
4. **`allure-report`**：合併兩組測試結果並產出 Allure HTML 報告，作為 Artifact（`allure-report`，保留 14 天）供於 [Actions 頁面](https://github.com/aa66777aa-jpg/TQA_Pracce/actions) 下載檢視。
5. **`deploy-pages`**：於 `main` / `master` 分支 `push` 或手動觸發時，自動將 Allure HTML 報告部署至 [GitHub Pages](https://aa66777aa-jpg.github.io/TQA_Pracce/)。

---

## 專案結構

```text
TQA_Pracce/
├── .github/
│   └── workflows/
│       └── ci.yml         # GitHub Actions CI 與 Allure 報告流程
├── pyproject.toml         # uv 專案與相依套件設定
├── uv.lock                # uv 套件鎖定檔
├── .python-version        # 專案指定 Python 版本
├── pytest.ini             # pytest 與日誌 / Allure 設定
├── justfile               # 常用測試、報告與維運指令
├── Readme.md              # 專案說明文件
├── spec.md                # 技術與測試規格書
├── AGENTS.md              # AI Agent 協作開發指南
├── LICENSE                # MIT 授權條款
├── Question_1/
│   ├── Modules.py         # 輪行臺北 API 請求與 Schema 斷言模組
│   └── test_API.py        # 參數化 API 測試腳本
└── Question_2/
    ├── Question_2.db      # SQLite 測試資料庫
    ├── Question_2.py      # SQL 查詢驗證測試腳本
    └── Question_2_Ans.docx # SQL 解答 Word 文件
```
