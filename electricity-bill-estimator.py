units = int(input("enter electricity units used this month:- "))

if units <= 100:
    bill = units * 5     #per unit cost rs.5 , you can change it according to yours units charge 
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

print(f"estimated electricity bill:- ₹{bill}")    #if you find your bill , please go and pay your electricity bill now 
