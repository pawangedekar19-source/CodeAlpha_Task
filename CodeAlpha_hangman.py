import random


words = ["apple", "banana", "orange", "mango", "grapes"]

# Select a random word
word = random.choice(words)


guessed_word = ["_"] * len(word)

incorrect_guesses = 0
max_incorrect_guesses = 6

print("=== Welcome to Hangman Game ===")


while incorrect_guesses < max_incorrect_guesses and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Incorrect guesses left:", max_incorrect_guesses - incorrect_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in word:
        
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("Correct guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")


if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)