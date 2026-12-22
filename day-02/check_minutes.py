"""Day 2: Conditionals (if / elif / else)
What you learn today:
- Comparison operators: <, ==, >, >=
- if / elif / else: run different code for different cases
- bool values: a comparison gives True or False

This builds on Day 1: we greet Furball, ask how many minutes you
practiced today, and check whether you reached the 20-minute goal.
"""


def greet(name: str) -> str:
    """Return Furball's greeting."""
    return f"你好，我是 Furball！{name}，今天也要一起練習嗎？"


def check_minutes(minutes: int, goal: int = 20) -> str:
    """Check today's practice against the goal and return a message."""
    if minutes < 0:
        # Negative minutes are impossible, so treat them as 0.
        minutes = 0

    if minutes >= goal:
        # The goal is reached (20 or more minutes).
        extra = minutes - goal
        if extra == 0:
            return "剛剛好！今天練滿 20 分鐘了，太棒了！"
        return f"超標了！今天練了 {minutes} 分鐘，比目標多 {extra} 分鐘！"
    elif minutes >= goal // 2:
        # At least half the goal, but not there yet.
        return f"快到了！今天練了 {minutes} 分鐘，再 {goal - minutes} 分鐘就達標了！"
    else:
        # Less than half the goal.
        return f"加油！今天練了 {minutes} 分鐘，離 20 分鐘還差 {goal - minutes} 分鐘。"


def weekly_minutes(minutes_per_day: int, days_per_week: int = 3) -> int:
    """Calculate total practice minutes in a week. Default is 3 days a week."""
    return minutes_per_day * days_per_week


def main() -> None:
    name = input("你叫什麼名字？").strip() or "朋友"
    print(greet(name))

    try:
        minutes = int(input("今天練了幾分鐘？（例如 20）"))
    except ValueError:
        # If the input is not a number, fall back to 20 minutes.
        print("我先用 20 分鐘幫你算喔。")
        minutes = 20

    # The new part today: use a conditional to judge the result.
    print(check_minutes(minutes))

    total = weekly_minutes(minutes)
    print(f"每天練 {minutes} 分鐘，一週練 3 天，總共是 {total} 分鐘！")


if __name__ == "__main__":
    main()
