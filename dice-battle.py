import random

while True:
  cmd = input("\npress enter to roll dice, choose between 1 to 6 (or 'q' to quit): ").strip().lower()
  if cmd == "q":
    break

  you = int(cmd)
  if you < 1 or you > 6:
      print("invalid input! enter a number between 1 and 6")
      continue

  you = random.randint(1, 6)
  cpu = random.randint(1, 6)
  print(f"you rolled: {you} | computer rolled: {cpu}")

  if you > cpu:
    print("you win!")
  elif you < cpu:
    print("computer wins!")
  else:
    print("it's a draw!")
