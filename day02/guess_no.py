import random
secret_number = random.randint(1, 50)
attempts = 0
print("Welcome to the Guessing Game!")
print("Guess a number between 1 and 50.")
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess < secret_number:
        print("Higher!")
    elif guess > secret_number:
        print("Lower!")
    else:
        print("Congratulations! You guessed it!")
        print("Total attempts:", attempts)
        break
