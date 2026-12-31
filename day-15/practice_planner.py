"""Day 15: Practice plan helper - Week 3 small project, part 1.

What you learn today:
- A list of dicts: the weekly plan is a list, and each item in
  the list is a dict with three keys: "day", "topic" and
  "minutes". Day 5 taught lists, Day 6 taught dicts; today
  they work together, because one dict alone cannot hold a
  whole week, and one list of plain numbers cannot hold the
  topic for each day.
- Saving and loading structured data: save_plan() writes the
  plan to practice_plan.txt, one line per day, in the shape
  "day,topic,minutes" (for example "星期一,複習變數與 f-string,20").
  load_plan() reads those lines back and rebuilds the same list
  of dicts, so the plan survives after the program ends.

This is the first version of the Week 3 small project. It
combines three Week 2 tools into one program: the menu from
Day 11/12, the dice from Day 13/14, and the practice log
from Day 9/10. Make a plan, check your progress against it,
or roll the dice for today -- all in one place.

Run it, pick 1 to make this week's plan with the dice, 2 to
see the plan, 3 to check how far along you are, 4 to roll
the dice for today, and 0 to leave.
"""

import random
from datetime import date

GOAL_MINUTES = 20

# Named constants from Day 14: the dice and the minutes per pip.
SIDES = 8
MINUTES_PER_PIP = 4

PLAN_FILE = "practice_plan.txt"
LOG_FILE = "practice_log.txt"

# The seven days of the week, in order. The plan takes the
# first few days from this list.
WEEKDAYS = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

# Furball's cheering lines, picked at random (Day 12).
CHEERS = [
    "Furball 說：今天也練得很棒！",
    "Furball 說：慢慢來，20 分鐘一下就到了！",
    "Furball 說：你比昨天又進步了一點點！",
    "Furball 說：練完記得休息一下，喝口水！",
    "Furball 說：明天見，我會在這裡等你！",
    "Furball 說：有計畫的練習，進步看得見！",
]

# Dice roll -> today's practice topic (a dict, from Day 14).
TOPICS = {
    1: "複習變數與 f-string",
    2: "練習條件判斷",
    3: "寫一個小迴圈",
    4: "寫一個小函式",
    5: "用串列整理練習紀錄",
    6: "挑戰：用字典記一週練習",
    7: "複習檔案讀寫",
    8: "挑戰：把兩個小工具合起來",
}


def roll_dice(sides: int) -> int:
    """Roll a dice with the given number of sides (from Day 14)."""
    return random.randint(1, sides)


def minutes_for_roll(roll: int) -> int:
    """Turn pips into minutes: each pip is MINUTES_PER_PIP minutes."""
    return roll * MINUTES_PER_PIP


def cheer() -> None:
    """Print one of Furball's cheering lines, picked at random."""
    print(random.choice(CHEERS))


def make_plan(days: int) -> list:
    """Build a weekly plan: a list of dicts, one dict per day.

    Each dict has three keys: "day" (the weekday), "topic"
    (picked by the dice) and "minutes" (the roll x 4 minutes).
    The dice decides the plan, so every week looks different.
    """
    plan = []
    for i in range(days):
        roll = roll_dice(SIDES)
        plan.append({
            "day": WEEKDAYS[i],
            "topic": TOPICS[roll],
            "minutes": minutes_for_roll(roll),
        })
    return plan


def save_plan(filename: str, plan: list) -> None:
    """Write the plan to a file, one line per day.

    Each line is "day,topic,minutes", for example
    "星期一,複習變數與 f-string,20". Writing with "w" replaces
    the old plan, because there is only one plan for the week.
    """
    with open(filename, "w", encoding="utf-8") as f:
        for item in plan:
            f.write(f"{item['day']},{item['topic']},{item['minutes']}\n")


def load_plan(filename: str) -> list:
    """Read the plan file back into a list of dicts.

    The reverse of save_plan(): split each line on the commas
    and rebuild the dict. No file yet means no plan yet, so
    return an empty list instead of crashing.
    """
    plan = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    day, topic, minutes = line.split(",")
                    plan.append({
                        "day": day,
                        "topic": topic,
                        "minutes": int(minutes),
                    })
                except ValueError:
                    print(f"（跳過看不懂的一行：{line}）")
    except FileNotFoundError:
        pass
    return plan


def load_sessions(filename: str) -> list:
    """Read the practice log and return a list of (label, minutes).

    Same helper as Day 12: each line is "2026-12-30,20". A broken
    line is skipped, and no file yet means no sessions.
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


def log_session(filename: str, minutes: int) -> None:
    """Append one session with today's date (from Day 10)."""
    today = date.today().isoformat()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{today},{minutes}\n")


def show_plan(plan: list) -> None:
    """Print the weekly plan, one day per line, plus the total."""
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    print("本週的練習計畫：")
    for item in plan:
        print(f"  {item['day']}：{item['topic']}，{item['minutes']} 分鐘")
    total = sum(item["minutes"] for item in plan)
    print(f"本週計畫總共 {total} 分鐘，{len(plan)} 天。")
    cheer()


def show_progress(plan: list, sessions: list) -> None:
    """Compare the plan with what was actually practiced.

    Planned minutes come from the plan; logged minutes come
    from practice_log.txt. The difference is what is left
    to do this week.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    planned = sum(item["minutes"] for item in plan)
    logged = sum(minutes for _label, minutes in sessions)
    left = planned - logged
    print(f"本週計畫 {planned} 分鐘，已經練了 {logged} 分鐘。")
    if left <= 0:
        print("計畫達成了！Furball 替你開心！")
        cheer()
    else:
        print(f"還差 {left} 分鐘就完成本週計畫，加油！")
        cheer()


def ask_days() -> int:
    """Ask how many days to practice this week (1 to 7)."""
    while True:
        try:
            days = int(input("這週想練幾天？（1～7）："))
        except ValueError:
            print("請輸入數字，例如 3。")
            continue
        if days < 1 or days > 7:
            print("天數要在 1 到 7 之間，再試一次。")
            continue
        return days


def roll_for_today() -> None:
    """Roll the dice for today, like Day 14, and offer to log it."""
    roll = roll_dice(SIDES)
    minutes = minutes_for_roll(roll)
    topic = TOPICS[roll]
    print(f"擲出了 {roll} 點！")
    print(f"今天的練習：{topic}，{minutes} 分鐘")
    if roll == SIDES:
        print("哇，擲出最大點數！今天是幸運日！")
    if minutes >= GOAL_MINUTES:
        print(f"達到 {GOAL_MINUTES} 分鐘目標了，太棒了！")
    else:
        print("不到 20 分鐘也沒關係，有練就有進步！")
    cheer()
    print()
    save = input(f"把今天的 {minutes} 分鐘記進練習紀錄嗎？(y/n)：").strip().lower()
    if save == "y":
        log_session(LOG_FILE, minutes)
        print(f"已經記下來了：{date.today().isoformat()}，{minutes} 分鐘。")


def show_menu() -> None:
    """Print the menu. Kept in its own function so main() stays short."""
    print()
    print("=== Furball 練習計畫小幫手 ===")
    cheer()
    print("1：製作本週的練習計畫（用骰子決定）")
    print("2：看本週的練習計畫")
    print("3：看本週進度（計畫 vs 實際）")
    print("4：今天擲骰子，決定今天練什麼")
    print("0：離開")
    print()


def main() -> None:
    plan = load_plan(PLAN_FILE)
    sessions = load_sessions(LOG_FILE)

    if not plan:
        print("第 3 週開始了！先用選項 1 做一份本週的練習計畫吧。")
        print()

    # The menu loop from Day 11: show the menu, run the chosen
    # action, and come back -- until the user picks 0.
    while True:
        show_menu()
        choice = input("請選一個數字：").strip()

        if choice == "1":
            days = ask_days()
            plan = make_plan(days)
            save_plan(PLAN_FILE, plan)
            print("計畫做好了，已經存進 practice_plan.txt！")
            show_plan(plan)
        elif choice == "2":
            show_plan(plan)
        elif choice == "3":
            sessions = load_sessions(LOG_FILE)
            show_progress(plan, sessions)
        elif choice == "4":
            roll_for_today()
        elif choice == "0":
            print("Furball 說：有計畫的一週，一定會很棒，明天見！")
            break
        else:
            print("沒有這個選項喔，請選 0、1、2、3 或 4。")


if __name__ == "__main__":
    main()
