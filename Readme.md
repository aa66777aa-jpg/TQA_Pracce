# TQA Practice

軟體測試開發工程師（QA Software Engineer in Test）實作練習專案，包含：

- **Question 1**：輪行臺北設施開放 API 自動化測試（`pytest` + `requests` + `Allure`）
- **Question 2**：SQL 查詢語句設計與 SQLite 驗證測試（`sqlite3` + `pytest` + `Allure`）

完整需求與驗證規格請參閱 [spec.md](./spec.md)。

---

## 線上版 Allure Report

https://silly-ganache-f912b0.netlify.app/

---

## 環境需求

- [uv](https://docs.astral.sh/uv/)（Python 套件與虛擬環境管理）
- [just](https://github.com/casey/just)（選用，用於執行 `justfile` 快捷指令）
- [Allure CLI](https://allurereport.org/docs/install/)（選用，用於本機產生與檢視 HTML 報告）

---

## 快速開始

### 1. 安裝並同步虛擬環境

```bash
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

## 專案結構

```text
TQA_Pracce/
├── pyproject.toml         # uv 專案與相依套件設定
├── uv.lock                # uv 套件鎖定檔
├── .python-version        # 專案指定 Python 版本
├── pytest.ini             # pytest 與日誌 / Allure 設定
├── justfile               # 常用測試、報告與維運指令
├── Readme.md              # 專案說明文件
├── spec.md                # 技術與測試規格書
├── AGENTS.md              # AI Agent 協作開發指南
├── Question_1/
│   ├── Modules.py         # 輪行臺北 API 請求與 Schema 斷言模組
│   └── test_API.py        # 參數化 API 測試腳本
└── Question_2/
    ├── Question_2.db      # SQLite 測試資料庫
    ├── Question_2.py      # SQL 查詢驗證測試腳本
    └── Question_2_Ans.docx # SQL 解答 Word 文件
```
