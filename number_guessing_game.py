import random

number = random.randint(1, 100)
guess = None
print("Guess a number between 1 and 100")

while guess != number:
    guess = int(input("enter your guess: "))

    if guess < number:
        print("too low!")
    elif guess >number:
        print("too high!")
    else:
        print("correct! you guessed it. ")    