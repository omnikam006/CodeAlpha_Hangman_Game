import random

WORDS = ["python", "computer", "science", "program", "coding"]

def display_word(word, guessed_letters):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)

def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("=== Welcome to Hangman! ===")
    print("Guess the word one letter at a time.")
    print(f"You can make {max_wrong_guesses} incorrect guesses.")

    while wrong_guesses < max_wrong_guesses:
        print("\\nWord:", display_word(secret_word, guessed_letters))
        print("Incorrect guesses left:", max_wrong_guesses - wrong_guesses)
        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in secret_word):
                print("\\nCongratulations! You guessed the word:", secret_word)
                return
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print("\\nGame over! The word was:", secret_word)

if __name__ == "__main__":
    play_hangman()
