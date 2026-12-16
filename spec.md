# TQA Practice 技術規格書（Spec）

本文件彙整「軟體測試開發工程師（QA Software Engineer in Test）實作題」的需求規格、測試架構、驗證規則與產出規範。

---

## 1. 專案目標與架構

本專案使用 `uv` 管理 Python 虛擬環境與相依套件，透過 `pytest` 執行自動化測試，並搭配 `Allure` 產出視覺化測試報告，以 `justfile` 統一日常開發與測試執行入口。

### 技術堆疊

| 類別 | 工具 / 套件 | 說明 |
| --- | --- | --- |
| 套件與環境管理 | `uv` (`pyproject.toml`, `uv.lock`) | 鎖定 Python 與套件版本，確保環境可重現 |
| 任務執行器 | `just` (`justfile`) | 統一測試、報告產生、Lint 與清理指令 |
| 測試框架 | `pytest` (`pytest.ini`) | 參數化測試、Live Logging 與 Allure 整合 |
| 測試報告 | `allure-pytest` + Allure CLI | 產出互動式 HTML 測試報告與 JSON 附件 |
| HTTP 請求 | `requests` | 使用 `requests.Session()` 呼叫開放 API |
| 資料庫驗證 | `sqlite3`（標準函式庫） | 驗證 Question 2 SQL 查詢語句結果 |
| 程式碼檢查 | `ruff`（dev dependency） | 靜態分析與程式碼格式化 |

---

## 2. 題目一：輪行臺北設施開放 API 自動化測試

### 2.1 測試對象

- **API Endpoint**：`GET https://wheelroute.gov.taipei/wheelrouteApi/api/facility/Get/{facilitytype}`
- **實作檔案**：
  - `Question_1/Modules.py`：封裝 API 呼叫與 Schema 斷言邏輯（`Get_facilitytype`）
  - `Question_1/test_API.py`：透過 `@pytest.mark.parametrize` 驅動各類別測試（`test_Run`）

### 2.2 測試需求

1. **狀態碼測試**：驗證 HTTP 回應狀態碼符合預期（預設 `200 OK`）。
2. **回應時間限制**：單次請求設定 `timeout=2` 秒，確保 API 在合理時間內回應。
3. **資料模式驗證（Schema Validation）**：針對回傳 JSON 陣列的**第一筆資料（`response.json()[0]`）**驗證欄位存在性與型態：
   - 通用欄位：`kind` (`str`)、`kname` (`str`)
   - 座標 / 位置欄位：
     - 當 `facilitytype in [11, 12, 13]`：`location` (`str`)
     - 其他 `facilitytype`：`lon` (`str`)、`lat` (`str`)、`X` (`str`)、`Y` (`str`)
   - 寬度 / 坡度欄位：
     - 當 `facilitytype == 15`：`width is None`、`slope is None`
     - 其他 `facilitytype`：`width` (`float`)、`slope` (`float`)
4. **正向與負向情境測試**：
   - 正向情境：涵蓋以下 14 種有效設施類別。
   - 負向情境：使用無效 `facilitytype`（如 `87`），驗證系統對無效參數的處理。

### 2.3 參數化測試矩陣

| `facilitytype` | 測試名稱（`title`） | 情境類型 |
| :---: | --- | :---: |
| `1` | 1 斜坡道 | 正向 |
| `3` | 3 路外停車場無障礙電梯 | 正向 |
| `4` | 4 公園 | 正向 |
| `7` | 7 捷運站出入口及公園無障礙出入口點位資料 | 正向 |
| `8` | 8 友善店家 | 正向 |
| `9` | 9 無障礙廁所 | 正向 |
| `11` | 11 人行道 | 正向 |
| `12` | 12 標線型人行道 | 正向 |
| `13` | 13 行穿線 | 正向 |
| `14` | 14 身障設施 | 正向 |
| `15` | 15 路邊停車場 | 正向 |
| `16` | 16 路邊停車格 | 正向 |
| `18` | 18 公車站 | 正向 |
| `20` | 20 捷運站 | 正向 |
| `87` | 模擬無效的參數或請求，驗證系統是否能夠正確處理錯誤 | 負向 |

---

## 3. 題目二：SQL 查詢語句設計與驗證

### 3.1 資料庫結構

- **實作與驗證檔案**：
  - `Question_2/Question_2.db`：SQLite 測試資料庫
  - `Question_2/Question_2.py`：以 `pytest` 執行 SQL 查詢並記錄結果
  - `Question_2/Question_2_Ans.docx`：題目要求交付之 Word 解答文件

#### 資料表定義

- **`table A`**：欄位包含 `id`、`sequence_id`
- **`table B`**：欄位包含 `sequence_id`、`create_time`（同一個 `sequence_id` 可能對應多筆紀錄）

### 3.2 查詢需求

1. 以 `table A` 為主表，使用 `LEFT JOIN` 關聯 `table B`。
2. 每個 `sequence_id` 僅保留 `table B` 中 `create_time` 最新（最大 / 降序第一筆）的資料；若 `table B` 無對應紀錄則保留 `NULL`。
3. 僅篩選 `table A.id = 'A123'` 的資料。
4. 輸出欄位僅包含 `table A` 的所有欄位與 `table B.create_time`。

### 3.3 範例資料與預期結果

- `table A` 範例：`('A123', 121)`, `('A123', 131)`, `('A123', 141)`, `('A124', 151)`, `('A125', 161)`
- `table B` 範例：`121` 有 3 筆（最新 `2024-09-02 15:17:51`），`131` 有 2 筆（最新 `2024-03-25 11:11:24`），`141` 無對應紀錄
- 預期結果：

| `id` | `sequence_id` | `create_time` |
| --- | :---: | --- |
| `A123` | `121` | `2024-09-02 15:17:51` |
| `A123` | `131` | `2024-03-25 11:11:24` |
| `A123` | `141` | `NULL` |

---

## 4. 測試設定、日誌與報告規範

依據 `pytest.ini`：

- `pythonpath = . Question_1`：確保自專案根目錄執行 `pytest` 時，可正確解析 `Question_1` 內模組匯入。
- `addopts`：`--tb=short -s -v --disable-warnings --alluredir allure-results --clean-alluredir`
- **即時與檔案日誌**：
  - 終端機與 `./logs/test.log` 皆以 `INFO` 等級輸出，格式為 `[%(asctime)s - %(filename)s - %(module)s - %(funcName)s - %(lineno)d] - [%(levelname)s - %(message)s]`。
- **Allure 報告**：
  - 每次執行測試會清除並重新輸出原始結果至 `allure-results/`。
  - 透過 `just report-gen` 產生靜態報告至 `allure-report/`，透過 `just report-open` 開啟瀏覽。
