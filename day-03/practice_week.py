"""Day 3: Loops (for / range)
What you learn today:
- for loop: repeat the same work for each day of the week
- range(): count from 1 to 7, one number at a time
- Accumulator pattern: add each day's minutes into a running total

This builds on Day 2: we ask for the minutes of each practice day,
check each day against the 20-minute goal, and add everything up.
"""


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


def ask_minutes(day: int) -> int:
    """Ask for one day's minutes and keep asking until the input is a number."""
    while True:
        try:
            value = int(input(f"第 {day} 天練了幾分鐘？（例如 20）"))
            return value
        except ValueError:
            # Not a number: ask again instead of crashing.
            print("請輸入數字，例如 20。")


def main() -> None:
    print("=== Furball 一週練習紀錄 ===")
    print("我們來記錄這一週 7 天的練習，看看總共練了多久！")
    print()

    total = 0
    goal_days = 0
    days = 7

    # The new part today: a for loop runs once for each day.
    for day in range(1, days + 1):
        minutes = ask_minutes(day)
        total += minutes  # Add today's minutes to the running total.

        result = check_minutes(minutes)
        print(f"第 {day} 天：{minutes} 分鐘，{result}")
        print()

        if minutes >= 20:
            goal_days += 1

    average = total / days
    print("=== 本週總結 ===")
    print(f"一週總共練了 {total} 分鐘，平均每天 {average:.1f} 分鐘。")
    print(f"有 {goal_days} 天達到 20 分鐘目標！")

    if goal_days == days:
        print("完美的一週！每天都達標，Furball 為你鼓掌！")
    elif goal_days >= 4:
        print("很棒！超過一半的天數都達標了，繼續保持！")
    else:
        print("慢慢來，下週再挑戰多一天達標吧！")


if __name__ == "__main__":
    main()
