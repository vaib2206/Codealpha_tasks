import random

word_categories = {
    "Programming": ["python", "java", "javascript", "coding"],
    "Fruits": ["apple", "mango", "banana", "orange"],
    "Animals": ["tiger", "lion", "elephant", "zebra"]
}

def play_game():

    category = random.choice(list(word_categories.keys()))
    word = random.choice(word_categories[category])

    guessed_letters = []
    attempts = 6

    print("\n" + "=" * 40)
    print("🎮 WELCOME TO HANGMAN GAME")
    print("=" * 40)
    print("Category:", category)

    while attempts > 0:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Attempts Left:", attempts)
        print("Guessed Letters:", " ".join(guessed_letters))

        if "_" not in display_word:
            print("\n🏆 Congratulations! You Won!")
            break

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only one letter.")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct Guess!")
        else:
            attempts -= 1
            print("❌ Wrong Guess!")

    if attempts == 0:
        print("\n💀 Game Over!")
        print("The word was:", word)

while True:
    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\n👋 Thanks for playing!")
        break