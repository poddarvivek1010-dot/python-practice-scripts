import random

while True:
  choice = input("\n1) toss coin  2) roll dice  q) quit: ").strip().lower()
  if choice == "q":
    break

  if choice == "1":
    print(f"coin landed on:- {random.choice(['Heads', 'Tails'])}")
  elif choice == "2":
    print(f"dice rolled:- {random.randint(1, 6)}")
  else:
    print("invalid option!! please, choose between 1, 2, or q.")
