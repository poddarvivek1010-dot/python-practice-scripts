while True:
  cmd = input("\npress enter to calculate interest (or 'q' to quit): ").strip().lower()
  if cmd == "q":
    break

  p = float(input("principal amount (₹): "))
  r = float(input("annual interest rate (%): "))
  t = float(input("time in years: "))

  SI = (p * r * t) / 100                #using simple interest formula
  CI = p * ((1 + r / 100) ** t) - p       #similarly, using compund interest formula

  print(f"simple interest: ₹{SI:.2f} | total: ₹{p + SI:.2f}")
  print(f"compound interest: ₹{CI:.2f} | total: ₹{p + CI:.2f}")
