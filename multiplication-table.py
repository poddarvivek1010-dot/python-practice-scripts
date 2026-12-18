number = int(input("enter a number for its multiplication table:- "))
limit = int(input("how many multiples do you want (e.g., 10)? "))

print(f"\n<<<<<<<< Table of {number} >>>>>>>>>")
for i in range(1, limit + 1):
    print(f"{number} x {i} = {number * i}")    
