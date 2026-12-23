"""Day 8: A practice timer (time / time.time / time.sleep / append mode)
What you learn today:
- import time brings in the time module; time.time() returns the
  current time as seconds since 1970-01-01 (a big float number)
- Subtract two time.time() values to measure how long something took
- time.sleep(1) pauses the program for 1 second (used for the 3-2-1 countdown)
- open(filename, "a") opens a file in append mode: new lines go at the
  end, and the old lines stay untouched (this solves the Day 7 challenge!)

This builds on Day 7: the timer records today's practice and appends
it to practice_log.txt, one line per session, like: 星期三,20
Run it again tomorrow and the log keeps growing.
"""


import time


def format_time(total_seconds: int) -> str:
    """Turn a number of seconds into a "minutes:seconds" string.

    Example: format_time(125) returns "2:05" (2 minutes and 5 seconds).
    // is floor division (how many whole minutes), % is the remainder.
    """
    minutes = int(total_seconds) // 60
    seconds = int(total_seconds) % 60
    return f"{minutes}:{seconds:02d}"


def countdown(seconds: int = 3) -> None:
    """Count down 3, 2, 1 before the practice starts, one second apart."""
    print("準備好了嗎？")
    for number in range(seconds, 0, -1):
        print(f"{number}...")
        time.sleep(1)
    print("開始！")
    print()


def check_minutes(minutes: int, goal: int = 20) -> str:
    """Check one day's practice against the goal and return a message."""
    if minutes < 0:
        # Negative minutes are impossible, so treat them as 0.
        minutes = 0

    if minutes >= goal:
        return "達標！"
    elif minutes >= goal // 2:
        return "快到了！"
    else:
        return "加油！"


def add_day(filename: str, name: str, minutes: int) -> None:
    """Append one day to the log file without erasing the old days.

    This is the Day 7 challenge, solved here: "a" mode means append.
    A new line is added at the end of the file, e.g. 星期三,20
    Unlike "w" mode, it never empties the file first.
    """
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{name},{minutes}\n")


def load_record(filename: str) -> dict:
    """Read the log file back and rebuild the dict record.

    Each line is cut at the comma into a day name and its minutes.
    If the file does not exist yet, return an empty dict instead
    of crashing (FileNotFoundError).
    """
    record = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                name, minutes = line.strip().split(",")
                record[name] = int(minutes)
    except FileNotFoundError:
        # No log yet: this is the very first session, so start empty.
        pass
    return record


def main() -> None:
    print("=== Furball 練習計時器 ===")
    print("按 Enter 開始計時，練完再按一次 Enter 停止，")
    print("計時結果會自動寫進 practice_log.txt！")
    print()

    day_name = input("今天星期幾？（例如 星期三）")
    goal_text = input("今天的目標是幾分鐘？（直接按 Enter 就是 20 分鐘）")
    goal = int(goal_text) if goal_text.strip() else 20
    print()

    countdown(3)

    # The stopwatch: remember the start time, then wait for Enter.
    start = time.time()
    input("計時中……練完按 Enter 停止。")
    elapsed = time.time() - start

    minutes = int(round(elapsed / 60))
    print()
    print(f"你練了 {format_time(elapsed)}（{elapsed:.1f} 秒），"
          f"大約是 {minutes} 分鐘。")
    print(f"今天的目標是 {goal} 分鐘：{check_minutes(minutes, goal)}")
    print()

    # Append today's result to the log (Day 7 challenge: append mode).
    filename = "practice_log.txt"
    add_day(filename, day_name, minutes)
    print(f"已經寫進 {filename} 了！目前的紀錄：")

    record = load_record(filename)
    for name, mins in record.items():
        print(f"  {name}：{mins} 分鐘")
    total = sum(record.values())
    print(f"總共練了 {total} 分鐘。")
    print()
    print("Furball 說：計時器幫你記住了，明天繼續喔！")


if __name__ == "__main__":
    main()
