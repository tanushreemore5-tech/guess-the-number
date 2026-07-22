import random

number = random.randint(1,100)
print("I'm thinking of a number between 1 and 100!")
guess = int(input("Enter your guess:"))

while guess != number:
    if  guess < number:
        print ("Too Low!")
    else:
        print ("Too High!")
    guess = int(input("Enter your guess:"))
print("Correct! You guessed it!")
        