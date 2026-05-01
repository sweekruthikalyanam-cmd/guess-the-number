import random

print("GUESS THE NUMBER between 1 to 100:")

a = random.randint(1, 100)

while True:
    b = int(input("Enter your guess: "))

    if b == a:
        print("You are correct 🎉")
        break
    elif b > a:
        print("LOWER")
    else:
        print("HIGHER")
