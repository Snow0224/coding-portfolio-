"""Day 5: Lists (index / methods / sorted)
What you learn today:
- A list keeps many values in order, under one name
- Index: list[0] is the first item, list[-1] is the last one
- Methods: .append() adds an item, .index() finds where a value sits
- Built-ins that love lists: len(), sum(), max(), min(), sorted()

This builds on Day 4: the same one-week practice record, but now the
minutes live in a list, and we play with that list to find the best
day, the worst day, and the week sorted from shortest to longest.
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


def best_day(minutes_list: list) -> int:
    """Return the day number (starting from 1) with the longest practice.

    max() finds the biggest value; .index() finds where it sits in the
    list. Add 1 because day numbers start at 1 but indexes start at 0.
    """
    return minutes_list.index(max(minutes_list)) + 1


def worst_day(minutes_list: list) -> int:
    """Return the day number (starting from 1) with the shortest practice."""
    return minutes_list.index(min(minutes_list)) + 1


def main() -> None:
    print("=== Furball 一週練習紀錄（串列版）===")
    print("今天 7 天的分鐘數都住在同一個串列裡！")
    print()

    days = 7
    minutes_list = []

    # Ask for each day's minutes and collect them in one list.
    for day in range(1, days + 1):
        minutes_list.append(ask_minutes(day))

    print()
    print("=== 你的串列長這樣 ===")
    print(f"minutes_list = {minutes_list}")
    print(f"一共有 {len(minutes_list)} 天的紀錄。")
    print()

    print("=== 一天一天看 ===")
    # Index starts at 0, so day 1 lives at index 0.
    for i in range(len(minutes_list)):
        print(f"第 {i + 1} 天：{minutes_list[i]} 分鐘，{check_minutes(minutes_list[i])}")
    print(f"第一天練了 {minutes_list[0]} 分鐘，最後一天練了 {minutes_list[-1]} 分鐘。")
    print()

    best = best_day(minutes_list)
    worst = worst_day(minutes_list)
    print("=== 本週之最 ===")
    print(f"練最久的是第 {best} 天（{max(minutes_list)} 分鐘）！")
    print(f"練最少的是第 {worst} 天（{min(minutes_list)} 分鐘）。")
    print(f"一週總共練了 {sum(minutes_list)} 分鐘，平均每天 {sum(minutes_list) / len(minutes_list):.1f} 分鐘。")
    print()

    print("=== 由少到多排一排 ===")
    print(f"排序後：{sorted(minutes_list)}")
    print(f"原來的串列沒變：{minutes_list}")
    print()

    # One more day? .append() grows the list by one item.
    extra = input("今天想再補練一天嗎？輸入分鐘數，跳過就直接按 Enter：")
    if extra.strip():
        try:
            minutes_list.append(int(extra))
            print(f"加進去了！現在串列有 {len(minutes_list)} 天：{minutes_list}")
        except ValueError:
            print("不是數字，這次就不加了。")

    print()
    print("Furball 說：串列把一週都裝在一起，找最長、最短、排序都變簡單了！")


if __name__ == "__main__":
    main()
