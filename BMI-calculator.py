# calculate your BMI and see how healthy you are !
while True:
  cmd = input("\npress enter to calculate BMI (or 'q' to quit): ").strip().lower()
  if cmd == "q":
    break

  weight = float(input("enter weight in kg: "))
  height_cm = float(input("enter height in cm: "))

  height_m = height_cm / 100
  bmi = weight / (height_m ** 2)

  if bmi < 18.5:
    status = "underweight, are you shy of eating or what ?"
  elif bmi < 25:
    status = "normal weight, but don't think you're Tom Cruise."
  elif bmi < 30:
    status = "overweight, you need to exercise lil kidoo!"
  else:
    status = "Obese"

  print(f"your BMI is {bmi:.2f} ({status})")
