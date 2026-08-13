import random
print("Guess the number between 1 to 100")
user = (input("Do you want to play the game? (yes/no): ")).lower()
if user != "yes":
    print("Maybe next time!")
    exit()
else:
    print("Great! Let's start the game.")
    user_number = int(input("Enter your number: "))
user_number = random.randint(1,100)
if user_number == 12:
    print("Congratulations! You guessed the correct number on your first try!")
    guess = None
    attempts = 0
    exit()
else:
    print("don't varry moddagudichi pooo dammuntey malli try chey !")
    guess = None
    attempts = 0
    while guess != user_number:
        print("Try again!")
        guess = int(input("Enter your guess: "))
        attempts += 1
        if guess < user_number:
            print("Too low!")
        elif guess > user_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the correct number {user_number} in {attempts} attempts.")
        
    