"""Day 10: A practice log adder (datetime / date arithmetic)
What you learn today:
- date.fromisoformat("2026-12-25") turns a date string back into
  a real date object, so we can do math with it (compare dates,
  subtract one day, and so on)
- timedelta(days=1) is "one day". Subtracting it from a date gives
  yesterday: date.today() - timedelta(days=1)
- Putting the two together, we can count a "streak": how many days
  in a row you practiced, ending today

This builds on Day 9: it solves the Day 9 challenge add_session()
-- writing today's date into practice_log.txt, one line per session,
like 2026-12-25,20 -- and it upgrades load_record() so it can read
both the old weekday format (星期三,20) and the new dated format.
If there is no log file yet, it writes a sample week first so you
can try the streak right away.
"""

from datetime import date, timedelta


def load_sessions(filename: str) -> list:
    """Read the log file and return a list of (label, minutes) pairs.

    Each line is cut at the comma into a label and its minutes.
    The label can be a date (2026-12-25) or a weekday name (星期三):
    both are kept as plain text here, and parse_date() sorts out
    which ones are real dates later. A broken line is skipped with
    try/except instead of crashing the whole program.
    If the file does not exist yet, return an empty list.
    """
    sessions = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    # Skip empty lines.
                    continue
                try:
                    label, minutes = line.split(",")
                    sessions.append((label, int(minutes)))
                except ValueError:
                    # Broken line: tell the user and keep going.
                    print(f"（跳過看不懂的一行：{line}）")
    except FileNotFoundError:
        # No log yet: the caller can decide what to do.
        pass
    return sessions


def add_session(filename: str, minutes: int) -> None:
    """Append one session with today's date (Day 9 challenge!).

    "a" mode appends to the end of the file instead of overwriting
    it, so yesterday's sessions stay. date.today().isoformat()
    gives today's date as text, like 2026-12-25, so each line is
    2026-12-25,20 -- date first, minutes second.
    """
    today = date.today().isoformat()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{today},{minutes}\n")


def parse_date(label: str):
    """Turn a label into a date object, or None if it is not a date.

    "2026-12-25" becomes a real date; a weekday name like 星期三
    has no year or month in it, so fromisoformat() fails and we
    return None. Returning None instead of crashing lets the caller
    simply skip the old-format lines.
    """
    try:
        return date.fromisoformat(label)
    except ValueError:
        return None


def streak(sessions: list) -> int:
    """Count how many days in a row you practiced, ending today.

    Walk backwards from today: today counts if it is in the log,
    then yesterday, then the day before, and so on. The first
    missing day stops the count. timedelta(days=1) steps back
    one day at a time.
    """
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


def sessions_on_goal(sessions: list, goal: int = 20) -> int:
    """Count how many sessions reached the goal (Day 8's idea, reused).

    Same counting loop as Day 6 and Day 9, but now the sessions come
    as a list of (label, minutes) pairs, so we unpack both values
    in the for loop and look at the minutes.
    """
    count = 0
    for _label, minutes in sessions:
        if minutes >= goal:
            count += 1
    return count


def write_sample_log(filename: str) -> None:
    """Write one sample week so the log has something to read.

    The sample is the same week we used in Days 5-7
    (20, 25, 10, 0, 20, 30, 15), dated the 7 days ending
    yesterday, so today's new session does not clash with it.
    """
    minutes = [20, 25, 10, 0, 20, 30, 15]
    first_day = date.today() - timedelta(days=7)
    with open(filename, "w", encoding="utf-8") as f:
        for i, minutes_today in enumerate(minutes):
            day = first_day + timedelta(days=i)
            f.write(f"{day.isoformat()},{minutes_today}\n")


def ask_minutes() -> int:
    """Ask how many minutes you practiced today, until it is a number.

    Same ask-again loop as Day 3: a non-number answer is caught by
    try/except and asked again, instead of crashing the program.
    A negative number is not a real practice time, so it is asked
    again too.
    """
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


def main() -> None:
    filename = "practice_log.txt"
    sessions = load_sessions(filename)

    if not sessions:
        print("還沒有練習紀錄，先幫你寫一週的範例資料，")
        print("之後可以把 Day 8、Day 9 真的 practice_log.txt 複製過來再跑一次。")
        print()
        write_sample_log(filename)
        sessions = load_sessions(filename)

    print("目前的練習紀錄：")
    for label, minutes in sessions:
        print(f"  {label}：{minutes} 分鐘")
    print()

    minutes = ask_minutes()
    add_session(filename, minutes)
    print(f"已經幫你記下來了：{date.today().isoformat()}，{minutes} 分鐘。")
    print()

    sessions = load_sessions(filename)
    total = sum(minutes for _label, minutes in sessions)
    on_goal = sessions_on_goal(sessions)
    days = streak(sessions)

    print(f"總共練了 {len(sessions)} 次、{total} 分鐘，")
    print(f"其中 {on_goal} 次達到 20 分鐘目標。")
    if days > 0:
        print(f"連續練習 {days} 天了，Furball 替你開心！")
    else:
        print("今天還沒開始連續紀錄，明天再來一天就連起來了！")
    print()
    print("Furball 說：每天記一筆，連續的天數會自己長出來！")


if __name__ == "__main__":
    main()
