import json
import random
from pathlib import Path


# 1. 埋下炸弹
record_path = Path(__file__).resolve().parent / "record.txt"
player_name = input("请输入你的玩家大名：")
bomb = random.randint(1, 100)
print("🎉 游戏开始！我已经偷偷想好了一个 1 到 100 之间的数字。")

count = 0

try:
    with open(record_path, "r", encoding="utf-8") as file:
        record = json.loads(file.read())
except FileNotFoundError:
    record = {}


def text_write(score, player_name):
    record[player_name] = score
    json_string = json.dumps(record, ensure_ascii=False)
    with open(record_path, "w", encoding="utf-8") as file:
        file.write(json_string)


# 2. 开启无限猜数字循环
while True:
    try:
        guess = int(input("👉 请输入你猜的数字: "))
    except ValueError:
        print("搞什么乱，只能输入数字！")
        continue

    count += 1

    # 3. 核心判断逻辑
    if guess > bomb:
        print("哎呀，猜大了！往下点。")

    elif guess < bomb:
        print("哎呀，猜小了！往上点。")

    else:
        print(f"🎊 BOOM！恭喜你，猜中了！炸弹就是 {bomb}！")
        print(f"你猜了 {count} 次。")

        if record and count < min(record.values()):
            print("天哪！你创造了全服最高纪录！")
        if not record:
            print("你创造了全服第一个纪录！")

        if player_name not in record:
            text_write(count, player_name)
        else:
            count_old = record[player_name]
            if count < count_old:
                text_write(count, player_name)
            else:
                print("很遗憾，你没有打破自己的记录。")

        break
