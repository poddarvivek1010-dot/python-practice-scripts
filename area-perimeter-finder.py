print("<<< 1. square >>>, <<< 2. rectangle >>>, <<< 3. triangle >>>")
choice = input("choose a shape between (1, 2 or 3):- ")

if choice == "1":
    side = float(input("enter side (in cm):- "))
    print(f"area of the square:- {side * side:.2f} sq cm \nperimeter of the square:- {4 * side:.2f} cm")
  
elif choice == "2":
    l = float(input("enter length (in cm):- "))
    b = float(input("enter breadth (in cm):- "))
    print(f"area of the rectangle:- {l * b:.2f} sq cm \nperimeter of the rectangle:- {2 * (l + b):.2f} cm")
  
elif choice == "3":
    base = float(input("enter base (in cm):- "))
    height = float(input("enter height (in cm):- "))
    s1 = float(input("enter second side (in cm):- "))
    s2 = float(input("enter third side (in cm):- "))
    print(f"area of the triangle:- {0.5 * base * height:.2f} sq cm \nperimeter of the triangle:- {base + s1 + s2:.2f} cm")
