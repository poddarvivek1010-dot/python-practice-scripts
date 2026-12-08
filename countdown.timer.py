import time

while True:
  val = input("\nenter countdown seconds (or 'q' to quit): ").strip().lower()
  if val == "q":
    break

  seconds = int(val)
  if seconds < 1:
    print("please enter at least 1 second.")  #enter a valid time if you really know how time runs :|
  elif seconds > 1000 :
    print(f"get yourself a timer watch bro, this ain't gonna work here, you PC will blow up!! ")
    break
 

  while seconds > 0:
    print(f"time left: {seconds}s")
    time.sleep(1)
    seconds -= 1

  print("time's up!, go home kidoo!!")
