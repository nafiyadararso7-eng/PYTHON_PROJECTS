import random
import time

options = ("rock", "paper", "scissors", "stop")
option2 = ("rock", "paper", "scissors")
player_win = 0
computer_win = 0
ties = 0
chances = 0
print("---------------welcome--------------")
while True:
    player = None
    print("=== Rock | Paper | Scissors ===")

    while player not in options:
        player = input("enter a choice from the options (stop to quit): ").lower()
    if player == "stop":
        break
    else:
        computer = random.choice(option2)
        chances += 1
        print("processing...")
        time.sleep(3)
        print(f"player:{player}")
        print(f"computer:{computer}")
        if player == computer:
            ties += 1

        # check the winning case
        elif (
            player == "rock"
            and computer == "scissors"
            or player == "scissors"
            and computer == "paper"
            or player == "paper"
            and computer == "rock"
        ):
            player_win += 1
        else:
            computer_win += 1
        if chances == 5:
            if player_win > computer_win:
                print(
                    f"🎉 Congratulations player wins with score: {player_win}, computer losses with score: {computer_win}!!"
                )
                print(f"ties: {ties}")
            elif player_win < computer_win:
                print(
                    f"💻computer wins with score: {computer_win} player losses with score: {player_win}!!"
                )
                print(f"ties: {ties}")
            break

        print("-------------------------------------")
