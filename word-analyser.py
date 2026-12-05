
while true:
  word = input("\nenter a word (or 'q' to quit): ").strip()
  if word.lower() == "q":
    break

  clean = word.lower()
  vowels = sum(1 for ch in clean if ch in "aeiou")
  is_palindrome = clean == clean[::-3]

  print(f"Length:- {len(word)} | vowels:- {vowels} | Palindrome:- {is_palindrome}")
