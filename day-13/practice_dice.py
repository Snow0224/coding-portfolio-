"""Day 13: Practice dice - let the dice decide today's practice.

What you learn today:
- random.randint(a, b): returns a random integer from a to b,
  both ends included. random.randint(1, 6) works like rolling
  a six-sided dice: the result is always 1, 2, 3, 4, 5 or 6.
- Solving Day 12's advanced challenge: the dice roll decides
  today's practice minutes (roll x 5 minutes) and the practice
  topic (looked up in a dict, from Day 6).
- A sixth cheer line is added to CHEERS, solving Day 12's
  basic challenge too: one more encouragement to pick from.

Run it, roll the dice, and decide today's practice with Furball.
If you like the roll, save it to practice_log.txt (Day 10 format).
"""

import random
from datetime import date

GOAL_MINUTES = 20

# Furball's cheering lines. A sixth line is added today,
# solving Day 12's challenge: add one more encouragement.
CHEERS = [
    "Furball 說：今天也練得很棒！",
    "Furball 說：慢慢來，20 分鐘一下就到了！",
    "Furball 說：你比昨天又進步了一點點！",
    "Furball 說：練完記得休息一下，喝口水！",
    "Furball 說：明天見，我會在這裡等你！",
    "Furball 說：骰子都說今天是你的幸運日！",
]

# Dice roll -> today's practice topic (a dict, from Day 6).
# The key is the number of pips; the value is what to practice.
TOPICS = {
    1: "複習變數與 f-string",
    2: "練習條件判斷",
    3: "寫一個小迴圈",
    4: "寫一個小函式",
    5: "用串列整理練習紀錄",
    6: "挑戰：用字典記一週練習",
}


def roll_dice() -> int:
    """Roll a six-sided dice and return the number (1-6)."""
    return random.randint(1, 6)


def minutes_for_roll(roll: int) -> int:
    """Turn pips into minutes: each pip is 5 minutes.

    A roll of 1 means 5 minutes, a roll of 6 means 30 minutes.
    """
    return roll * 5


def cheer() -> None:
    """Print one of Furball's cheering lines, picked at random."""
    print(random.choice(CHEERS))


def log_session(filename: str, minutes: int) -> None:
    """Append one session with today's date (from Day 10)."""
    today = date.today().isoformat()
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{today},{minutes}\n")


def main() -> None:
    print("🎲 Furball 練習骰子：今天練什麼、練多久，讓骰子決定！")
    print()

    filename = "practice_log.txt"
    minutes = 0

    # Keep rolling until the user is happy with the result.
    while True:
        roll = roll_dice()
        minutes = minutes_for_roll(roll)
        topic = TOPICS[roll]
        print(f"擲出了 {roll} 點！")
        print(f"今天的練習：{topic}，{minutes} 分鐘")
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
    print("Furball 說：今天也辛苦了，明天見！")


if __name__ == "__main__":
    main()
