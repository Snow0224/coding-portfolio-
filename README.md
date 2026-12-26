# 何何思柔的程式履歷表

每天一小步，用 Python 從基礎開始，慢慢累積成可以放在 GitHub 上的作品集。

## 漸進式路線

- **第 1 週：Python 基礎** — 變數、輸入輸出、條件、迴圈、函式、串列與字典
- **第 2 週：小工具** — 練習計時、待辦清單、檔案讀寫、簡單測試
- **第 3 週：小專案** — 鋼琴與繪畫練習紀錄、Furball 小遊戲
- **第 4 週：整理成履歷** — README、專案說明、截圖與使用方式

每天的程式都放在 `day-01`、`day-02`……的資料夾裡，每個資料夾都有自己的說明。程式裡的備註（註解）都用英文寫。

## 進度

- **Day 1（2026-12-17）**：跟 Furball 打招呼、算一週練習總分鐘數 — 變數、f-string、函式、try / except（`day-01/hello_furball.py`）
- **Day 2（2026-12-17）**：今天練夠 20 分鐘了嗎 — 條件判斷 if / elif / else、比較運算子（`day-02/check_minutes.py`）
- **Day 3（2026-12-18）**：一週練了多久 — for 迴圈、range()、累加器、while 輸入重問（`day-03/practice_week.py`）
- **Day 4（2026-12-19）**：把重複的程式包成函式 — def、參數與預設值、return、函式呼叫函式（`day-04/practice_functions.py`）
- **Day 5（2026-12-20）**：把一週裝進串列 — list、索引、append、len / sum / max / min / sorted（`day-05/practice_lists.py`）
- **Day 6（2026-12-21）**：用名字找一週的練習 — dict、鍵值配對、.get()、.keys() / .values() / .items()（`day-06/practice_dicts.py`）
- **Day 7（2026-12-22）**：把練習紀錄存成檔案 — open()、with、檔案讀寫、.strip() / .split()、解 Day 6 小挑戰 days_on_goal（`day-07/practice_file.py`）
- **Day 8（2026-12-23）**：練習計時器 — time 模組、time.time() 量時間、time.sleep() 倒數、"a" 附加模式、解 Day 7 小挑戰 add_day（`day-08/practice_timer.py`）
- **Day 9（2026-12-24）**：練習紀錄查看器 — datetime 印今天日期、字串乘法畫長條圖、tuple 一次回傳兩個答案、解 Day 8 小挑戰 sessions_on_goal（`day-09/practice_report.py`）
- **Day 10（2026-12-25）**：練習紀錄新增器 — date.fromisoformat() 把日期字串讀回日期、timedelta 算連續練習天數、解 Day 9 小挑戰 add_session（`day-10/practice_logger.py`）
- **Day 11（2026-12-26）**：練習小幫手選單 — while True 選單迴圈、break 離開、if / elif 分派選項，把 Day 8～10 的功能收進一支程式（`day-11/practice_menu.py`）

## 怎麼跑

需要 Python 3.10 以上。

```bash
python3 day-01/hello_furball.py
```

## 怎麼上傳到 GitHub

1. 在 GitHub 新建一個空的 repo，名字是 `coding-portfolio-`（Snow0224/coding-portfolio-，公開；建的時候名字後面多了一個 `-`，之後可以在 GitHub 設定裡改名）
2. 在這個資料夾裡執行：

```bash
git init
git add .
git commit -m "Day 1: Python 基礎與 Furball 問候程式"
git branch -M main
git remote add origin https://github.com/Snow0224/coding-portfolio-.git
git push -u origin main
```

之後每天加新的一天，就再 `git add .`、`git commit`、`git push` 一次。
