"""Day 6: Dictionaries (key / value / .get / .items)
What you learn today:
- A dict pairs each key with a value: {"Mon": 20, "Tue": 25}
- Access a value by its key: record["Mon"] -> 20
- .get(key, default) is the safe way to look up a key that may not exist
- .keys(), .values() and .items() let you loop over the whole dict

This builds on Day 5: the same one-week practice record, but now each
day has a NAME as its key, so we can ask "how long did I practice on
Wednesday?" instead of "what is at index 2?"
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


def ask_minutes(day_name: str) -> int:
    """Ask for one day's minutes and keep asking until the input is a number."""
    while True:
        try:
            value = int(input(f"{day_name}練了幾分鐘？（例如 20）"))
            return value
        except ValueError:
            # Not a number: ask again instead of crashing.
            print("請輸入數字，例如 20。")


def days_above_average(record: dict) -> int:
    """Count how many days are above the week's average minutes.

    This is the Day 5 challenge, solved with a dict: .values() gives us
    all the minutes, and .items() lets us walk through each day.
    """
    values = list(record.values())
    average = sum(values) / len(values)
    count = 0
    for minutes in values:
        if minutes > average:
            count += 1
    return count


def main() -> None:
    print("=== Furball 一週練習紀錄（字典版）===")
    print("今天每一「天」都有名字，分鐘數就住在名字底下！")
    print()

    # Day names are the keys, minutes are the values.
    day_names = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    record = {}

    # Ask for each day's minutes and store them under the day's name.
    for name in day_names:
        record[name] = ask_minutes(name)

    print()
    print("=== 你的字典長這樣 ===")
    print(f"record = {record}")
    print(f"一共有 {len(record)} 天的紀錄。")
    print()

    print("=== 一天一天看 ===")
    # .items() gives us each (key, value) pair, one at a time.
    for name, minutes in record.items():
        print(f"{name}：{minutes} 分鐘，{check_minutes(minutes)}")
    print()

    print("=== 直接問某一天 ===")
    # Look up a value by its key, like looking up a word in a dictionary.
    print(f"星期三練了 {record['星期三']} 分鐘。")
    print()

    # .get() returns a default instead of crashing when the key is missing.
    rest_day = record.get("休息日", 0)
    print(f"休息日練了 {rest_day} 分鐘（字典裡沒有「休息日」，所以拿到預設值 0）。")
    print()

    best_name = max(record, key=record.get)
    worst_name = min(record, key=record.get)
    print("=== 本週之最 ===")
    print(f"練最久的是{best_name}（{record[best_name]} 分鐘）！")
    print(f"練最少的是{worst_name}（{record[worst_name]} 分鐘）。")
    print(f"一週總共練了 {sum(record.values())} 分鐘，"
          f"平均每天 {sum(record.values()) / len(record):.1f} 分鐘。")
    print(f"有 {days_above_average(record)} 天超過平均！")
    print()

    # Add a new key: a bonus practice day.
    extra = input("今天想再補練一天嗎？輸入分鐘數，跳過就直接按 Enter：")
    if extra.strip():
        try:
            record["補練日"] = int(extra)
            print(f"加進去了！現在字典有 {len(record)} 天：{record}")
        except ValueError:
            print("不是數字，這次就不加了。")

    print()
    print("Furball 說：字典用名字找東西，比用位置找快多了！")


if __name__ == "__main__":
    main()
