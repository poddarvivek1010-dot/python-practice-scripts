from datetime import date

dob_input = input("enter your date of birth (YYYY-MM-DD):- ").strip()     #write your exact DOB to get correct result
year, month, day = map(int, dob_input.split("-"))

born = date(year, month, day)
today = date.today()
days_lived = (today - born).days

print(f"\nyou have lived exactly {days_lived:,} days ({days_lived * 24:,} hours)!")
