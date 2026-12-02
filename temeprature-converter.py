while True:
  print("\n(a) celsius to fahrenheit  (b) Fahrenheit to Celsius  (q) Quit")
  choice = input("choose: ").strip().lower()

  if choice == "q":
    break 
  elif choice == "a":
    c = float(input("enter temperature in °C: "))
    f = (c * 9 / 5) + 32
    print(f"{c}°C = {f:.2f}°F")
  elif choice == "b":
    f = float(input("enter temperature in °F: "))
    c = (f - 32) * 5 / 9
    print(f"{f}°F = {c:.2f}°C")
  else:
    print("invalid option.")
