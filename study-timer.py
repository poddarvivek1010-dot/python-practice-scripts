import time

minutes = int(input("enter study minutes:- "))    # after copying this code please try to concentrate on your studies not the timer .....
seconds = minutes * 60

print(f"focus timer started for {minutes} minute(s)...")

while seconds > 0:
  mins, secs = divmod(seconds, 60)
  print(f"\rtime left: {mins:02d}:{secs:02d}", end="")
  time.sleep(1)
  seconds -= 1

print("\ntime's up! take a well-earned break and start doom-scrolling") 
