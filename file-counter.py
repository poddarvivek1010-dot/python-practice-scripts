filename = input("enter file name (e.g., notes.txt):- ").strip()   #here you can check any of your file 

try:
  with open(filename, "r", encoding="utf-8") as f:
    lines = f.readlines()
    words = sum(len(line.split()) for line in lines)
    print(f"lines: {len(lines)} | words: {words}")
except FileNotFoundError:
  print("file not found. please, check the name and try again.")
