# you can check here the number of days in any specific year or can check whether it's a leap year or not 

days_in_a_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

while True:
  val = input("\nenter a year (or 'q' to quit): ").strip().lower()
  if val == "q":
    break

  year = int(val)
  if year < 1:
    print("invalid year! please enter a positive year (1 or higher).")
    continue
    
  month = int(input("enter month number (1-12): "))

  if month < 1 or month > 12:
    print("invalid month! enter either 1 to 12 or may be get some classes about 'how many months are there in a year?'.")
    continue

  is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
  days = 29 if (month == 2 and is_leap) else days_in_a_month[month - 1]

  print(f"year {year} , leap year:- {is_leap} | days in month {month} are total:- <<< {days} >>>")
