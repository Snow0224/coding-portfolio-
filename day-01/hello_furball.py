"""Day 1: Python basics
What you learn today:
- Variables: store data for later use
- input(): ask the user for data
- f-strings: put variables inside a sentence
- Functions: wrap a piece of code so it can be reused
- try / except: keep the program running when the input is not a number
"""


def greet(name: str) -> str:
    """Return Furball's greeting."""
    return f"你好，我是 Furball！{name}，今天也要一起練習嗎？"


def weekly_minutes(minutes_per_day: int, days_per_week: int = 3) -> int:
    """Calculate total practice minutes in a week. Default is 3 days a week."""
    return minutes_per_day * days_per_week


def main() -> None:
    name = input("你叫什麼名字？").strip() or "朋友"
    print(greet(name))

    try:
        minutes = int(input("今天想練幾分鐘？（例如 20）"))
    except ValueError:
        # If the input is not a number, fall back to 20 minutes.
        print("我先用 20 分鐘幫你算喔。")
        minutes = 20

    total = weekly_minutes(minutes)
    print(f"每天練 {minutes} 分鐘，一週練 3 天，總共是 {total} 分鐘！")


if __name__ == "__main__":
    main()
