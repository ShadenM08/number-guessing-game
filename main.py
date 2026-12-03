import random

running = True
while running:
    number = random.randint(1, 100)

    while True:
        try:
            guess = int(input("Guess a number from 1 to 100: "))

            if 1 <= guess <= 100:
                break
            else:
                print("Please enter a number from 1 to 100")

        except ValueError:
            print("Invalid input, please enter a whole number.")

    while guess != number:

        if guess > number:
            print("Too high!")
        elif guess < number:
            print("Too low!")
        while True:
            try:
                guess = int(input("Try again!"))
                if 1 <= guess <= 100:
                    break
                else:
                    print("Please enter a number between 1 and 100.")

            except ValueError:
                print("Invalid input! Please enter a whole number.")

    print("You guessed correctly!")

    again = input("Would you like to play again? (yes/no): ").lower()

    while again not in ["yes", "y", "no", "n"]:
        print("Invalid answer. Please enter yes or no.")
        again = input("Would you like to play again? (yes/no): ").lower()

    if again == "yes" or again == "y":
        pass

    elif again == "no" or again == "n":
        running = False