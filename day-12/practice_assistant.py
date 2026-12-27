"""Day 12: A upgraded practice assistant (random cheers + goal streak)
What you learn today:
- Importing a module: "import random" brings in Python's random
  module, a toolbox of ready-made functions. You do not write the
  code yourself; you just import it and call its functions.
- random.choice(): picks one item at random from a list. Here it
  picks one of Furball's cheering lines each time the menu shows,
  so the greeting is different every time.
- Solving Day 11's challenge: option 4 calls goal_streak(), which
  counts how many days in a row you reached the 20-minute goal,
  ending today. One missed or short day stops the count.

Run it, pick 1 to add a session, 2 for the weekly report,
3 for your streak, 4 for your on-goal streak, and 0 to leave.
"""

import random
from datetime import date, timedelta

GOAL_MINUTES = 20

# Furball's cheering lines. random.choice() picks one each time.
CHEERS = [
    "Furball 說：今天也練得很棒！",
    "Furball 說：慢慢來，20 分鐘一下就到了！",
    "Furball 說：你比昨天又進步了一點點！",
    "Furball 說：練完記得休息一下，喝口水！",
    "Furball 說：明天見，我會在這裡等你！",
]


def cheer() -> None:
    """Print one of Furball's cheering lines, picked at random."""
    print(random.choice(CHEERS))


def load_sessions(filename: str) -> list:
    """Read the log file and return a list of (label, minutes) pairs.

    Same helper as Day 10: each line is "2026-12-25,20" or an old
    weekday line like "星期三,20". A broken line is skipped with
    try/except instead of crashing. No file yet means no sessions.
    """
    sessions = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    label, minutes = line.split(",")
                    sessions.append((label, int(minutes)))
                except ValueError:
                    print(f"（跳過看不懂的一行：{line}）")
    except FileNotFoundError:
        pass
    return sessions


def add_session(filename: str, minutes: int) -> None:
    """Append one session with today's date (from Day 10)."""
    today = date.today().isoformat()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{today},{minutes}\n")


def parse_date(label: str):
    """Turn a label into a date object, or None if it is not a date."""
    try:
        return date.fromisoformat(label)
    except ValueError:
        return None


def streak(sessions: list) -> int:
    """Count how many days in a row you practiced, ending today."""
    practiced = set()
    for label, _minutes in sessions:
        day = parse_date(label)
        if day is not None:
            practiced.add(day)

    count = 0
    day = date.today()
    while day in practiced:
        count += 1
        day = day - timedelta(days=1)
    return count


def goal_streak(sessions: list, goal: int = GOAL_MINUTES) -> int:
    """Count consecutive days ending today that reached the goal.

    This solves Day 11's challenge. Build a set of the dates that
    reached the goal, then walk backwards from today: keep counting
    while each day is in the set, and stop at the first day that
    is missing or did not reach the goal.
    """
    on_goal_days = set()
    for label, minutes in sessions:
        day = parse_date(label)
        if day is not None and minutes >= goal:
            on_goal_days.add(day)

    count = 0
    day = date.today()
    while day in on_goal_days:
        count += 1
        day = day - timedelta(days=1)
    return count


def show_report(sessions: list) -> None:
    """Print a short weekly report: total, average, on-goal count.

    Same idea as Day 9, shortened: one line per session with a
    small bar chart, then the totals. One star means 5 minutes.
    """
    if not sessions:
        print("還沒有練習紀錄，先選 1 記一筆吧！")
        return

    print("練習週報：")
    for label, minutes in sessions:
        stars = "★" * (minutes // 5)
        print(f"  {label}：{minutes} 分鐘 {stars}")

    total = sum(minutes for _label, minutes in sessions)
    average = total / len(sessions)
    on_goal = sum(1 for _label, minutes in sessions if minutes >= GOAL_MINUTES)
    print(f"總共練了 {len(sessions)} 次、{total} 分鐘，平均每天 {average:.1f} 分鐘，")
    print(f"其中 {on_goal} 次達到 {GOAL_MINUTES} 分鐘目標。")


def ask_minutes() -> int:
    """Ask how many minutes you practiced today, until it is a number."""
    while True:
        try:
            minutes = int(input("今天練了幾分鐘？"))
        except ValueError:
            print("請輸入數字，例如 20。")
            continue
        if minutes < 0:
            print("分鐘數不能是負數，再試一次。")
            continue
        return minutes


def show_menu() -> None:
    """Print the menu. Kept in its own function so main() stays short."""
    print()
    print("=== Furball 練習小幫手 ===")
    cheer()
    print("1：記一筆今天的練習")
    print("2：看練習週報")
    print("3：看連續練習幾天")
    print("4：只看達標的連續天數")
    print("0：離開")
    print()


def main() -> None:
    filename = "practice_log.txt"
    sessions = load_sessions(filename)

    if not sessions:
        print("還沒有練習紀錄，先幫你寫一週的範例資料，")
        print("之後可以把 Day 8、Day 9 真的 practice_log.txt 複製過來再跑一次。")
        print()
        minutes = [20, 25, 10, 0, 20, 30, 15]
        first_day = date.today() - timedelta(days=7)
        with open(filename, "w", encoding="utf-8") as f:
            for i, minutes_today in enumerate(minutes):
                day = first_day + timedelta(days=i)
                f.write(f"{day.isoformat()},{minutes_today}\n")
        sessions = load_sessions(filename)

    # The menu loop: show the menu, run the chosen action, and
    # come back to the menu again -- until the user picks 0 and
    # break ends the loop.
    while True:
        show_menu()
        choice = input("請選一個數字：").strip()

        if choice == "1":
            minutes = ask_minutes()
            add_session(filename, minutes)
            print(f"已經幫你記下來了：{date.today().isoformat()}，{minutes} 分鐘。")
            sessions = load_sessions(filename)
        elif choice == "2":
            show_report(sessions)
        elif choice == "3":
            days = streak(sessions)
            if days > 0:
                print(f"連續練習 {days} 天了，Furball 替你開心！")
            else:
                print("今天還沒開始連續紀錄，明天再來一天就連起來了！")
        elif choice == "4":
            days = goal_streak(sessions)
            if days > 0:
                print(f"連續 {days} 天都達到 {GOAL_MINUTES} 分鐘目標，太厲害了！")
            else:
                print(f"今天還沒達標 {GOAL_MINUTES} 分鐘，選 1 記一筆達標的練習就連起來了！")
        elif choice == "0":
            print("Furball 說：今天也辛苦了，明天見！")
            break
        else:
            print("沒有這個選項喔，請選 0、1、2、3 或 4。")


if __name__ == "__main__":
    main()
