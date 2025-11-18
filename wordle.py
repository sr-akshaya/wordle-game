import random

words = ["apple", "train", "chair", "phone", "water", "light", "smile", "grape"]
answer = random.choice(words)

print("===== WORDLE GAME =====")
print("Guess the 5-letter word. You have 6 chances!\n")

attempts = 6

for attempt in range(1, attempts + 1):
    guess = input(f"Attempt {attempt}/6 - Enter your guess: ").lower()

    if len(guess) != 5:
        print("Please enter exactly 5 letters.\n")
        continue

    result = ""  

    for i in range(5):
        if guess[i] == answer[i]:
            result += "🟩"
        elif guess[i] in answer:
            result += "🟨"
        else:
            result += "⬛"

    print("Result :", result, "\n")

    if guess == answer:
        print("🎉 Congratulations! You guessed the word!")
        break
else:
    print("❌ Game Over! The correct word was:", answer)
