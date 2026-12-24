print("find:- <<< 1. speed >>>  <<< 2. distance >>>  <<< 3. time >>>")
choice = input("choose one option between (1, 2 or 3):- ")

if choice == "1":
    d = float(input("enter distance (in km):- "))
    t = float(input("enter time (in hours):- "))
    print(f"speed = {d / t:.2f} km/h")
elif choice == "2":
    s = float(input("enter speed (in km/h):- "))
    t = float(input("enter time (in hours):- "))
    print(f"distance = {s * t:.2f} km")
elif choice == "3":
    d = float(input("enter distance (in km):- "))
    s = float(input("enter speed (in km/h):- "))
    print(f"time = {d / s:.2f} hours")
