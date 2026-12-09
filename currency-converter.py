rates = {"USD": 84.5, "EUR": 91.0, "GBP": 107.0}  #US Dollar, Euro and Great British Pound

while True:
  print("\n1) INR to Foreign  2) Foreign to INR  q) Quit")
  choice = input("choose: ").strip().lower()
  if choice == "q":
    break

  currency = input("currency (USD, EUR, GBP): ").strip().upper()
  if currency not in rates:
    print("unsupported currency detected!")
    continue

  amount = float(input("enter your amount:- "))
  if choice == "1":
    print(f"₹{amount:.2f} = {amount / rates[currency]:.2f} {currency}")
  elif choice == "2":
    print(f"{amount:.2f} {currency} = ₹{amount * rates[currency]:.2f}")
  else:
    print("invalid option!!")
