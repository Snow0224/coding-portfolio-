"""Day 14: Practice dice, eight-sided edition - the dice grows up.

What you learn today:
- Named constants: SIDES and MINUTES_PER_PIP are written once at
  the top, in ALL_CAPS, and used everywhere below. Changing the
  dice from 6 sides to 8 sides now means changing one number,
  not hunting through the whole program. This is the fix for
  "magic numbers": a bare 6 or 5 in the code does not explain
  itself, but SIDES = 8 does.
- Solving Day 13's challenge: the dice is now eight-sided,
  random.randint(1, SIDES), with two new topics for 7 and 8.
  Because 8 x 5 = 40 minutes is too long, the conversion is now
  roll x 4 minutes, so the range is 4 to 32 minutes.

Run it, roll the eight-sided dice, and let Furball decide
today's practice. Week 2 ends here: Days 8-14 are all small
tools, and next week they join together into a small project.
"""

import random
from datetime import date

GOAL_MINUTES = 20

# Named constants: change the dice here, and the whole program
# follows. SIDES is how many faces the dice has;
# MINUTES_PER_PIP is how many minutes each pip is worth.
SIDES = 8
MINUTES_PER_PIP = 4

# Furball's cheering lines, picked at random (Day 12).
CHEERS = [
    "Furball 說：今天也練得很棒！",
    "Furball 說：慢慢來，20 分鐘一下就到了！",
    "Furball 說：你比昨天又進步了一點點！",
    "Furball 說：練完記得休息一下，喝口水！",
    "Furball 說：明天見，我會在這裡等你！",
    "Furball 說：骰子都說今天是你的幸運日！",
    "Furball 說：八面骰都站在你這邊！",
]

# Dice roll -> today's practice topic (a dict, from Day 6).
# Two new topics today: 7 reviews file reading and writing
# (Day 7), and 8 is a challenge that mixes two small tools.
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
    """Roll a dice with the given number of sides.

    sides is a parameter (Day 4): the same function now rolls
    any dice, not just a six-sided one.
    """
    return random.randint(1, sides)


def minutes_for_roll(roll: int) -> int:
    """Turn pips into minutes: each pip is MINUTES_PER_PIP minutes.

    A roll of 1 means 4 minutes, a roll of 8 means 32 minutes.
    """
    return roll * MINUTES_PER_PIP


def cheer() -> None:
    """Print one of Furball's cheering lines, picked at random."""
    print(random.choice(CHEERS))


def log_session(filename: str, minutes: int) -> None:
    """Append one session with today's date (from Day 10)."""
    today = date.today().isoformat()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{today},{minutes}\n")


def main() -> None:
    print(f"🎲 Furball 練習骰子（{SIDES} 面版）：今天練什麼、練多久，讓骰子決定！")
    print()

    filename = "practice_log.txt"
    minutes = 0

    # Keep rolling until the user is happy with the result.
    while True:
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
        again = input("再擲一次嗎？(y/n)：").strip().lower()
        if again != "y":
            break
        print()

    save = input(f"把今天的 {minutes} 分鐘記進練習紀錄嗎？(y/n)：").strip().lower()
    if save == "y":
        log_session(filename, minutes)
        print(f"已經記下來了：{date.today().isoformat()}，{minutes} 分鐘。")
    print("Furball 說：第 2 週完成了！明天開始做小專案，明天見！")


if __name__ == "__main__":
    main()
