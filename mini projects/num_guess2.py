import random

answer = random.randint(1, 100)
attempts = 5
print("-------------------------------------------------")
print("---------welcome to number guessing game---------")
print("-------------------------------------------------")
print("select a number 1-100")

while True:
    print("        ")
    guess = input("enter your guess (q for quit)?: ")
    if guess == "q":
        break
    elif guess.isdigit():
        guess = int(guess)
        attempts -= 1

        if guess < 1 or guess > 100:
            print("The number is not in the range of 1-100")
            print("select a number 1-100")
            print(f"you are left with {attempts}")

        elif guess < answer:
            print("too low!!")
            print(f"you are left with {attempts}")

        elif guess > answer:
            print("too high!!")
            print(f"you are left with {attempts}")

        else:
            print("correct!!")
            print("press q to quit")
            break

        if attempts == 0:
            print(f"game over correct answer is:{answer}")
            print("press q to quit")
    else:
        print("invalid guess")
        print("select a number 1-100")
