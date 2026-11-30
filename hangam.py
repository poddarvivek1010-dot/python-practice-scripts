import random

CATEGORIES = {
    "country": [
        "india",
        "japan",
        "brazil",
        "canada",
        "france",
        "egypt",
        "italy",
        "nepal",
        "spain",
        "south Korea"
    ],
    "fruit": [
        "mango",
        "banana",
        "apple",
        "orange",
        "papaya",
        "grapes",
        "cherry",
        "guava",
    ],
}

def play_hangman():
  category = random.choice(list(CATEGORIES.keys()))
  secret = random.choice(CATEGORIES[category])
  guessed = set()
  lives = 6

  print(f"welcome to Hangman! hint — category: {category}")
  while lives > 0:
    display = [letter if letter in guessed else "_" for letter in secret]
    print("\nWord:", " ".join(display))
    print(f"lives left: {lives} | guessed: {', '.join(sorted(guessed))}")

    if "_" not in display:
      print(f"you won! The {category.lower()} was '{secret.title()}'.")
      return

    guess = input("guess a letter: ").strip().lower()
    if len(guess) != 1 or not guess.isalpha():
      print("enter a single letter.")
      continue
    if guess in guessed:
      print("you already guessed that letter.")
      continue

    guessed.add(guess)
    if guess not in secret:
      lives -= 1
      print("wrong guess!")

  print(f"\ngame over! the {category.lower()} was '{secret.title()}'.")

if __name__ == "__main__":
  play_hangman()
