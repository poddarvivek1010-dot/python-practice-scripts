while True:
  text = input("\ntype a paragraph (or 'q' to quit): ").strip()   # write any paragraph you wanna know it's total word, characters and more.
  if text.lower() == "q":
    break

  words = len(text.split())
  chars = len(text)
  sentences = text.count(".") + text.count("!") + text.count("?")

  print(f"total words:- {words} | total characters:- {chars} | total sentences:- {sentences}")
