
import random

words = ["python", "apple", "school", "computer", "mobile"]

word = random.choice(words)
guessed = []
chances = 6

print("Welcome to Hangman Game!")

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if all(letter in guessed for letter in word):
        print("You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in word and guess not in guessed:
        guessed.append(guess)
        print("Correct!")
    else:
        chances -= 1
        print("Wrong guess! Chances left:", chances)

if chances == 0:
    print("Game Over! Word was:", word)