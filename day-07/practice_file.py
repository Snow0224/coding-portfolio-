"""Day 7: Saving the practice record to a file (open / with / read / write)
What you learn today:
- open(filename, "w") creates a text file and lets you write into it
- "with open(...) as f:" closes the file for you, even if something goes wrong
- f.write(line) writes one line; remember the "\\n" at the end of each line
- open(filename, "r") reads the file back; f.readlines() gives a list of lines
- .strip() removes the trailing newline; .split(",") cuts a line into pieces

This builds on Day 6: the same one-week dict record, but now it lives
in a real file (practice_record.txt) instead of only in memory. Next time
you run the program, the old record is still there on disk.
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


def days_on_goal(record: dict, goal: int = 20) -> int:
    """Count how many days reached the goal.

    This is the Day 6 challenge, solved here: walk through the dict
    with .items() and count every day whose minutes reach the goal.
    """
    count = 0
    for name, minutes in record.items():
        if minutes >= goal:
            count += 1
    return count


def days_above_average(record: dict) -> int:
    """Count how many days are above the week's average minutes."""
    values = list(record.values())
    average = sum(values) / len(values)
    count = 0
    for minutes in values:
        if minutes > average:
            count += 1
    return count


def save_record(record: dict, filename: str) -> None:
    """Save the dict record to a text file, one day per line.

    Each line looks like: 星期一,20
    "w" mode means write: it creates the file, or empties it first
    if the file already exists.
    """
    with open(filename, "w", encoding="utf-8") as f:
        for name, minutes in record.items():
            f.write(f"{name},{minutes}\n")


def load_record(filename: str) -> dict:
    """Read the text file back and rebuild the dict record.

    "r" mode means read. Each line is cut at the comma into a day
    name and its minutes; .strip() removes the newline at the end.
    """
    record = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            name, minutes = line.strip().split(",")
            record[name] = int(minutes)
    return record


def main() -> None:
    print("=== Furball 一週練習紀錄（檔案版）===")
    print("今天開始，紀錄不只留在記憶體裡，還會存成檔案！")
    print()

    # Day names are the keys, minutes are the values.
    day_names = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    record = {}

    # Ask for each day's minutes and store them under the day's name.
    for name in day_names:
        record[name] = ask_minutes(name)

    print()
    print("=== 把紀錄存進檔案 ===")
    filename = "practice_record.txt"
    save_record(record, filename)
    print(f"存好了！檔案名字是 {filename}，裡面長這樣：")

    # Show the raw file contents, exactly as they sit on disk.
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read(), end="")

    print()
    print("=== 從檔案讀回來 ===")
    # The record now comes from the file, not from what we typed.
    loaded = load_record(filename)
    print(f"讀回來的字典：{loaded}")
    print()

    print("=== 本週成績單 ===")
    total = sum(loaded.values())
    average = total / len(loaded)
    best_name = max(loaded, key=loaded.get)
    worst_name = min(loaded, key=loaded.get)
    print(f"一週總共練了 {total} 分鐘，平均每天 {average:.1f} 分鐘。")
    print(f"練最久的是{best_name}（{loaded[best_name]} 分鐘）！")
    print(f"練最少的是{worst_name}（{loaded[worst_name]} 分鐘）。")
    print(f"有 {days_on_goal(loaded)} 天達到 20 分鐘目標！")
    print(f"有 {days_above_average(loaded)} 天超過平均！")
    print()
    print("Furball 說：檔案幫你記住了，下次打開還在喔！")


if __name__ == "__main__":
    main()
