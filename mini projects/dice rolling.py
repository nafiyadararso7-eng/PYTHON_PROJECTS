import random

print("======= welcome ======")
# dictionary
dice_art = {
    1: ("┌─────────┐", "│         │", "│    ●    │", "│         │", "└─────────┘"),
    2: ("┌─────────┐", "│ ●       │", "│         │", "│       ● │", "└─────────┘"),
    3: ("┌─────────┐", "│●        │", "│    ●    │", "│        ●│", "└─────────┘"),
    4: ("┌─────────┐", "│ ●     ● │", "│         │", "│ ●     ● │", "└─────────┘"),
    5: ("┌─────────┐", "│ ●     ● │", "│    ●    │", "│ ●     ● │", "└─────────┘"),
    6: ("┌─────────┐", "│ ●  ●  ● │", "│ ●  ●  ● │", "│ ●  ●  ● │", "└─────────┘"),
}
dice = []
num_dice = int(input("how many times to roll the dice?: "))

for die in range(num_dice):  # die is a single element in dice
    dice.append(random.randint(1, 6))  # this will store the random rice per round
# for die in range(num_dice):
# for line in dice_art.get(dice[die]):
#     print(line, end="")

for line in range(5):
    for die in dice:
        print(dice_art.get(die)[line], end="")

    print()
