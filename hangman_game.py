import random

def hangman():
    words = ["python", "codealpha", "developer", "program", "script"]
    secret_word = random.choice(words).lower()
    
    guessed_letters = set()
    incorrect_guesses = 0
    max_attempts = 6
    
    print("=== Welcome to Hangman! ===")
    
    while incorrect_guesses < max_attempts:
        display_word = "".join([letter if letter in guessed_letters else "_" for letter in secret_word])
        print(f"\nWord: {' '.join(display_word)}")
        print(f"Remaining attempts: {max_attempts - incorrect_guesses}")
        
        if "_" not in display_word:
            print("\nCongratulations! You guessed the word correctly!")
            break
            
        guess = input("Guess a letter: ").lower().strip()
        
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single valid letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
            
        guessed_letters.add(guess)
        
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")
            
    if incorrect_guesses == max_attempts:
        print(f"\nGame Over! The word was: {secret_word}")

if __name__ == "__main__":
    hangman()
