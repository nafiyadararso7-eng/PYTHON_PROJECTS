# number guessing game
import random

secret_number = random.randint(1, 10)
attempts = 0
print("-------------welcome to the game---------------")
while True:
    guess = int(input("guess a number 1-10 : "))
    attempts += 1
    guess_left = 5 - attempts
    if guess > secret_number:
        print("too high!!")
        print(f"guess left:{guess_left}")
    elif guess < secret_number:
        print("too low!!")
        print(f"guess left:{guess_left}")
    else:
        print("correct")
        break
    if attempts == 5:
        print(f"game over number is: {secret_number}")
print(f"attempts: {attempts}")
