import math

a = int(input("enter your first number:- "))
b = int(input("enter your second number:- "))

hcf = math.gcd(a, b)
lcm = math.lcm(a, b)

print(f"\nHCF (GCD) of {a} and {b}:- {hcf}")     # HCF = Highest Common Factor or, GCD = Greatest Common Divisor
print(f"LCM of {a} and {b}:- {lcm}")
