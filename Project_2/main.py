import random
from collections import Counter
import re

# Number Guessing Game
def guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number (1-100): "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < number:
                print("Too Low! Try Again.")

            elif guess > number:
                print("Too High! Try Again.")

            else:
                score = max(100 - (attempts - 1) * 10, 10)

                print("\nCongratulations! You Won!")
                print("Correct Number:", number)
                print("Total Attempts:", attempts)
                print("Your Score:", score)
                break

        except ValueError:
            print("Invalid input! Enter a number.")


# Word Counter
def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name (sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = re.findall(r"\b\w+\b", text.lower())

        word_count = len(words)
        character_count = len(text)

        frequency = Counter(words)

        print("\nTotal Words:", word_count)
        print("Total Characters:", character_count)

        print("\nWord Frequency:")

        for word, count in frequency.most_common():
            print(word, ":", count)

        if frequency:
            print("\nMost Used Word:", frequency.most_common(1)[0][0])
        else:
            print("\nFile is empty.")

    except FileNotFoundError:
        print("File not found! Please check the file name.")


# Main Menu
while True:

    print("\n==============================")
    print(" NUMBER GUESSING & WORD COUNTER")
    print("==============================")

    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        guessing_game()

    elif choice == "2":
        word_counter()

    elif choice == "3":
        print("Thank you for using this program!")
        break

    else:
        print("Invalid choice! Try again.")