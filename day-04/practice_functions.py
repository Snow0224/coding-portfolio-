"""Day 4: Functions (def / parameters / return)
What you learn today:
- def: pack a chunk of code into a reusable function
- Parameters: pass values into a function, with a default if you skip one
- return: send a result back to the caller, instead of printing it
- Reuse: one function can call another function to do its job

This builds on Day 3: the same one-week practice tracker, but now every
step is a small function, and main() just puts them together.
"""


def check_minutes(minutes: int, goal: int = 20) -> str:
    """Check one day's practice against the goal and return a message.

    The goal has a default value of 20, so you can call this function
    with just the minutes and it still works.
    """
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


def average(total: int, days: int) -> float:
    """Return the average minutes per day."""
    return total / days


def count_goal_days(minutes_list: list, goal: int = 20) -> int:
    """Count how many days reached the goal.

    This function calls check_minutes() for each day, so we only write
    the goal rule once and reuse it everywhere.
    """
    count = 0
    for minutes in minutes_list:
        if check_minutes(minutes, goal) == "達標！":
            count += 1
    return count


def cheer(goal_days: int, days: int) -> str:
    """Return a cheer message based on how many days hit the goal."""
    if goal_days == days:
        return "完美的一週！每天都達標，Furball 為你鼓掌！"
    elif goal_days >= days // 2:
        return "很棒！超過一半的天數都達標了，繼續保持！"
    else:
        return "慢慢來，下週再挑戰多一天達標吧！"


def main() -> None:
    print("=== Furball 一週練習紀錄（函式版）===")
    print("和 Day 3 一樣的紀錄，但每一步都是一個小函式！")
    print()

    days = 7
    minutes_list = []

    # Ask for each day's minutes and collect them in a list.
    for day in range(1, days + 1):
        minutes = ask_minutes(day)
        minutes_list.append(minutes)
        print(f"第 {day} 天：{minutes} 分鐘，{check_minutes(minutes)}")
        print()

    total = sum(minutes_list)
    goal_days = count_goal_days(minutes_list)

    print("=== 本週總結 ===")
    print(f"一週總共練了 {total} 分鐘，平均每天 {average(total, days):.1f} 分鐘。")
    print(f"有 {goal_days} 天達到 20 分鐘目標！")
    print(cheer(goal_days, days))


if __name__ == "__main__":
    main()
