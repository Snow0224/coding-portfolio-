"""Day 9: A practice log report (datetime / string multiplication)
What you learn today:
- from datetime import date: date.today() gives today's date, so the
  report can print when it was made (e.g. 2026-12-24)
- Multiplying a string repeats it: "*" * 3 is "***". We use this to
  draw a simple bar chart, one star per 5 minutes of practice
- A function can return more than one answer at once by returning
  a tuple, like (best_day_name, best_minutes)

This builds on Day 8: it reads the practice_log.txt the timer wrote
(one line per session, like 星期三,20), and it solves the Day 8
challenge sessions_on_goal() -- counting how many sessions reached
the goal. If there is no log file yet, it writes a sample week first
so you can try the report right away.
"""

from datetime import date


def load_record(filename: str) -> dict:
    """Read the log file back and rebuild the dict record.

    Each line is cut at the comma into a day name and its minutes.
    A broken line (no comma, or not a number) is skipped with
    try/except instead of crashing the whole report.
    If the file does not exist yet, return an empty dict.
    """
    record = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    # Skip empty lines.
                    continue
                try:
                    name, minutes = line.split(",")
                    record[name] = int(minutes)
                except ValueError:
                    # Broken line: tell the user and keep going.
                    print(f"（跳過看不懂的一行：{line}）")
    except FileNotFoundError:
        # No log yet: the caller can decide what to do.
        pass
    return record


def sessions_on_goal(record: dict, goal: int = 20) -> int:
    """Count how many sessions reached the goal (Day 8 challenge!).

    This is almost the same as Day 6's days_on_goal(), but now the
    record comes from the log file instead of a dict we typed by hand.
    """
    count = 0
    for minutes in record.values():
        if minutes >= goal:
            count += 1
    return count


def best_session(record: dict) -> tuple:
    """Find the best session and return (day name, minutes) together.

    max() with key=record.get picks the key with the biggest value.
    Returning two things at once is called a tuple: the caller can
    unpack it with: name, minutes = best_session(record)
    """
    name = max(record, key=record.get)
    return name, record[name]


def print_bar_chart(record: dict) -> None:
    """Draw one bar per day: one star for every 5 minutes.

    String multiplication does the drawing: "*" * 4 is "****".
    A 30-minute day gets 6 stars, a 10-minute day gets 2 stars.
    """
    print("每天的練習長條圖（一個 ★ 代表 5 分鐘）：")
    for name, minutes in record.items():
        stars = "★" * (minutes // 5)
        print(f"  {name}：{stars} {minutes} 分鐘")


def write_sample_log(filename: str) -> None:
    """Write one sample week so the report has something to read.

    This is the same week we used in Days 5-7: 20, 25, 10, 0, 20, 30, 15.
    If you already have a real practice_log.txt from Day 8, copy it
    into this folder instead and the report will read the real one.
    """
    sample = {
        "星期一": 20,
        "星期二": 25,
        "星期三": 10,
        "星期四": 0,
        "星期五": 20,
        "星期六": 30,
        "星期日": 15,
    }
    with open(filename, "w", encoding="utf-8") as f:
        for name, minutes in sample.items():
            f.write(f"{name},{minutes}\n")


def main() -> None:
    filename = "practice_log.txt"
    record = load_record(filename)

    if not record:
        print("還沒有練習紀錄，先幫你寫一週的範例資料，")
        print("之後可以把 Day 8 真的 practice_log.txt 複製過來再跑一次。")
        print()
        write_sample_log(filename)
        record = load_record(filename)

    # The report header: today's date comes from datetime.
    today = date.today()
    print(f"=== Furball 練習週報（{today}）===")
    print()

    total = sum(record.values())
    average = total / len(record)
    on_goal = sessions_on_goal(record)
    best_name, best_minutes = best_session(record)

    print(f"這週總共練了 {len(record)} 次、{total} 分鐘，")
    print(f"平均每次 {average:.1f} 分鐘。")
    print(f"有 {on_goal} 次練習達到 20 分鐘目標！")
    print(f"最厲害的一次是 {best_name}，練了 {best_minutes} 分鐘。")
    print()

    print_bar_chart(record)
    print()
    print("Furball 說：數字會說話，繼續練，下週的星星會更多！")


if __name__ == "__main__":
    main()
