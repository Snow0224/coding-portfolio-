"""Day 18: Practice plan helper v4 - Week 3 small project, part 4.

What you learn today:
- Removing from a list: remove_day() finds the dict for one
  day and takes it out with plan.remove(item). The list gets
  shorter by one day, and the shorter plan is saved with
  save_plan() like the rest. One warning: never remove items
  while looping over the same list -- find the item first,
  then remove it after the loop.
- Sorting back to weekday order: sorted(plan, key=weekday_order)
  puts the plan back in Monday-to-Sunday order, even after
  days were added out of order with add_day(). The key
  function returns WEEKDAYS.index(day), the weekday's
  position in the week, and sorted() compares those numbers.

This is version 4 of the Week 3 small project (Day 15). It
solves Day 17's challenge: the plan can now lose a day,
and it can be viewed back in weekday order.

Run it, pick 1 to make this week's plan with the dice, 2 to
see the plan, 3 to check your progress, 4 to roll the dice
for today, 5 to change one day, 6 to add one day, 7 to see
the plan sorted by minutes, 8 to remove one day, 9 to see
the plan back in weekday order, and 0 to leave.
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

# A rest day has 0 minutes and this topic.
REST_TOPIC = "休息"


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


def change_day(plan: list, day: str, minutes: int) -> bool:
    """Change one day's minutes, in place (Day 15's challenge).

    Walk through the list, find the dict whose "day" matches,
    and set its "minutes" right there. The dict object in the
    list is changed itself, so there is no need to build a new
    list or put anything back. Returns True when the day was
    found, False when the plan has no such day.

    minutes == 0 means a rest day: the topic becomes "休息".
    """
    for item in plan:
        if item["day"] == day:
            item["minutes"] = minutes
            if minutes == 0:
                item["topic"] = REST_TOPIC
            return True
    return False


def add_day(plan: list, day: str, topic: str, minutes: int) -> bool:
    """Add one new day to the plan (Day 16's challenge).

    append() puts the new dict at the end of the list, so the
    plan grows by one day. Returns False when the day is
    already in the plan (use change_day() to change it
    instead) or when the plan already has all 7 days -- a
    week only has 7 days. Returns True when the day was
    added, and the caller saves the plan afterwards.
    """
    if len(plan) >= 7:
        return False
    for item in plan:
        if item["day"] == day:
            return False
    plan.append({
        "day": day,
        "topic": topic,
        "minutes": minutes,
    })
    return True


def remove_day(plan: list, day: str) -> bool:
    """Remove one day from the plan (Day 17's challenge).

    Walk through the list, find the dict whose "day" matches,
    and take it out with plan.remove(item). The list gets
    shorter by one day, and the caller saves the shorter
    plan afterwards. Returns True when the day was found
    and removed, False when the plan has no such day.

    Why not remove inside the loop? Changing a list while
    looping over it can skip items, because the loop's
    position moves on while the items shift left. So find
    the item first, and remove it only after the loop --
    here the return does that for us, right inside the loop
    but only after the item was found.
    """
    for item in plan:
        if item["day"] == day:
            plan.remove(item)
            return True
    return False


def minutes_of(item: dict) -> int:
    """Return one day's minutes, for sorted()'s key.

    sorted() calls this little function on every dict in
    the plan and compares the numbers it gets back, fewest
    first. A rest day has 0 minutes, so it comes first.
    """
    return item["minutes"]


def weekday_order(item: dict) -> int:
    """Return one day's position in the week, for sorted()'s key.

    WEEKDAYS.index(day) is 0 for 星期一, 1 for 星期二, and
    so on up to 6 for 星期日. sorted() compares those
    numbers, so the plan comes back in Monday-to-Sunday
    order -- even after days were added out of order with
    add_day(). Like minutes_of(), it only tells sorted()
    what to compare; the plan itself is not changed.
    """
    return WEEKDAYS.index(item["day"])


def set_rest_day(plan: list, day: str) -> bool:
    """Turn one day of the plan into a rest day (0 minutes).

    A small wrapper around change_day(): a rest day is just a
    day with 0 minutes and the topic "休息".
    """
    return change_day(plan, day, 0)


def save_plan(filename: str, plan: list) -> None:
    """Write the plan to a file, one line per day.

    Each line is "day,topic,minutes", for example
    "星期一,複習變數與 f-string,20". Writing with "w" replaces
    the old plan, because there is only one plan for the week.
    A rest day is saved as "星期三,休息,0".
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


def is_rest_day(item: dict) -> bool:
    """True when this day of the plan is a rest day (0 minutes)."""
    return item["minutes"] == 0


def show_plan(plan: list) -> None:
    """Print the weekly plan, one day per line, plus the total.

    Rest days are printed as rest days, and the total counts
    only practice minutes -- a rest day adds 0 anyway.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    print("本週的練習計畫：")
    for item in plan:
        if is_rest_day(item):
            print(f"  {item['day']}：休息日，好好放鬆！")
        else:
            print(f"  {item['day']}：{item['topic']}，{item['minutes']} 分鐘")
    total = sum(item["minutes"] for item in plan)
    practice_days = sum(1 for item in plan if not is_rest_day(item))
    rest_days = len(plan) - practice_days
    print(f"本週計畫總共 {total} 分鐘，練 {practice_days} 天", end="")
    if rest_days:
        print(f"，休息 {rest_days} 天。")
    else:
        print("。")
    cheer()


def show_plan_sorted(plan: list) -> None:
    """Print the plan ordered by minutes, fewest first.

    sorted(plan, key=minutes_of) returns a NEW list in
    minutes order -- the plan itself keeps its weekday
    order, and the saved file is not changed either.
    A rest day has 0 minutes, so it comes first.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    print("本週計畫，依分鐘數由少到多：")
    ordered = sorted(plan, key=minutes_of)
    for item in ordered:
        if is_rest_day(item):
            print(f"  {item['day']}：休息日，好好放鬆！（0 分鐘）")
        else:
            print(f"  {item['day']}：{item['topic']}，{item['minutes']} 分鐘")
    print("（原本的計畫還是照星期排，下次選 2 看就知道了。）")


def show_plan_weekday_order(plan: list) -> None:
    """Print the plan back in Monday-to-Sunday order.

    After add_day() puts new days at the end, the plan may
    no longer be in weekday order -- 星期四 added later
    sits after 星期三, for example. sorted(plan,
    key=weekday_order) returns a NEW list ordered by each
    day's position in WEEKDAYS, so the plan reads in weekday
    order again. The plan itself and the saved file are not
    changed, just like option 7.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    print("本週計畫，照星期一到星期日排好：")
    ordered = sorted(plan, key=weekday_order)
    for item in ordered:
        if is_rest_day(item):
            print(f"  {item['day']}：休息日，好好放鬆！（0 分鐘）")
        else:
            print(f"  {item['day']}：{item['topic']}，{item['minutes']} 分鐘")
    print("（只是換個順序看，計畫本身和存檔都沒有變。）")


def show_progress(plan: list, sessions: list) -> None:
    """Compare the plan with what was actually practiced.

    Planned minutes come from the plan; logged minutes come
    from practice_log.txt. The difference is what is left
    to do this week. Rest days count as 0 planned minutes,
    so they never count as missed practice.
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


def ask_weekday(prompt: str, plan: list) -> str:
    """Ask which weekday, by number, and return its name.

    Shows only the days that are actually in the plan, so the
    user cannot pick a day that is not there. Returns "" when
    the user picks 0 (meaning "none").
    """
    print(prompt)
    for i, item in enumerate(plan, start=1):
        print(f"  {i}：{item['day']}")
    print("  0：不要")
    while True:
        try:
            choice = int(input("請選一個數字："))
        except ValueError:
            print("請輸入數字。")
            continue
        if choice == 0:
            return ""
        if 1 <= choice <= len(plan):
            return plan[choice - 1]["day"]
        print("沒有這個選項，再試一次。")


def ask_new_weekday(plan: list) -> str:
    """Ask which weekday to add, from the days not in the plan.

    Only the weekdays that are not in the plan yet are
    shown. Returns "" when there is no weekday left to add
    (the plan already has all 7 days) or the user picks 0.
    """
    planned_days = [item["day"] for item in plan]
    left = [day for day in WEEKDAYS if day not in planned_days]
    if not left:
        print("計畫裡已經有七天了，一週只有七天，沒辦法再加！")
        return ""
    print("想加哪一天？")
    for i, day in enumerate(left, start=1):
        print(f"  {i}：{day}")
    print("  0：不要")
    while True:
        try:
            choice = int(input("請選一個數字："))
        except ValueError:
            print("請輸入數字。")
            continue
        if choice == 0:
            return ""
        if 1 <= choice <= len(left):
            return left[choice - 1]
        print("沒有這個選項，再試一次。")


def ask_minutes() -> int:
    """Ask for the new minutes for one day (0 means a rest day)."""
    while True:
        try:
            minutes = int(input("改成幾分鐘？（0 就是休息日）："))
        except ValueError:
            print("請輸入數字，例如 20。")
            continue
        if minutes < 0:
            print("分鐘數不能是負數，再試一次。")
            continue
        return minutes


def change_one_day(plan: list) -> None:
    """Menu option 5: change one day of the plan, then save it."""
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    show_plan(plan)
    day = ask_weekday("想改哪一天？", plan)
    if not day:
        print("好，計畫保持不變。")
        return
    minutes = ask_minutes()
    change_day(plan, day, minutes)
    save_plan(PLAN_FILE, plan)
    if minutes == 0:
        print(f"{day}改成休息日了，已經存好了！")
    else:
        print(f"{day}改成 {minutes} 分鐘了，已經存好了！")
    show_plan(plan)


def add_one_day(plan: list) -> None:
    """Menu option 6: add one day to the plan, then save it.

    The dice decides the new day's topic and minutes, just
    like make_plan(). add_day() appends the new dict, and
    save_plan() writes the longer plan back to the file.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    day = ask_new_weekday(plan)
    if not day:
        print("好，計畫保持不變。")
        return
    roll = roll_dice(SIDES)
    topic = TOPICS[roll]
    minutes = minutes_for_roll(roll)
    print(f"骰子決定了：{day}練「{topic}」，{minutes} 分鐘。")
    if add_day(plan, day, topic, minutes):
        save_plan(PLAN_FILE, plan)
        print(f"{day}加進計畫了，已經存好了！")
    else:
        print(f"{day}已經在計畫裡了，沒辦法再加一次。")
    show_plan(plan)


def remove_one_day(plan: list) -> None:
    """Menu option 8: remove one day from the plan, then save it.

    Pick the day from the plan, and remove_day() takes it
    out with plan.remove(item). save_plan() writes the
    shorter plan back to the file, so the day is gone for
    good -- add it back later with option 6 if you change
    your mind.
    """
    if not plan:
        print("還沒有本週計畫，先選 1 做一份吧！")
        return

    show_plan(plan)
    day = ask_weekday("想拿掉哪一天？", plan)
    if not day:
        print("好，計畫保持不變。")
        return
    if remove_day(plan, day):
        save_plan(PLAN_FILE, plan)
        print(f"{day}已經從計畫裡拿掉了，已經存好了！")
    else:
        print(f"計畫裡沒有{day}，沒辦法拿掉。")
    show_plan(plan)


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
    print("=== Furball 練習計畫小幫手 v4 ===")
    cheer()
    print("1：製作本週的練習計畫（用骰子決定）")
    print("2：看本週的練習計畫")
    print("3：看本週進度（計畫 vs 實際）")
    print("4：今天擲骰子，決定今天練什麼")
    print("5：改一天的計畫（換分鐘數，或改成休息日）")
    print("6：加一天的計畫（用骰子決定主題和分鐘數）")
    print("7：依分鐘數由少到多看計畫")
    print("8：拿掉一天的計畫")
    print("9：照星期一到星期日看計畫")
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
            rest = ask_weekday("要不要留一天當休息日？", plan)
            if rest:
                set_rest_day(plan, rest)
                print(f"{rest}是休息日，好好放鬆！")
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
        elif choice == "5":
            change_one_day(plan)
        elif choice == "6":
            add_one_day(plan)
        elif choice == "7":
            show_plan_sorted(plan)
        elif choice == "8":
            remove_one_day(plan)
        elif choice == "9":
            show_plan_weekday_order(plan)
        elif choice == "0":
            print("Furball 說：有計畫的一週，一定會很棒，明天見！")
            break
        else:
            print("沒有這個選項喔，請選 0 到 9。")


if __name__ == "__main__":
    main()
