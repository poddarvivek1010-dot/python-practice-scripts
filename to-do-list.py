tasks = []

while True:
  action = input("\n1) add  2) view  3) remove  q) quit: ").strip().lower()
  if action == "q":
    break
  elif action == "1":
    task = input("enter a new task:- ").strip()
    if task:
      tasks.append(task)
      print("added!!")
  elif action == "2":
    for i, item in enumerate(tasks, 1):
      print(f"{i}. {item}")
  elif action == "3":
    num = int(input("task number to remove:- "))
    if 1 <= num <= len(tasks):
      print(f"removed:- {tasks.pop(num - 1)}")
