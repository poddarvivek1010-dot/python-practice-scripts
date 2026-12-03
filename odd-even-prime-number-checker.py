while True:
  val = input("\nenter a number to check if it is even, odd or prime -> (or 'q' to quit): ").strip().lower()
  if val == "q":
    break

  num = int(val)
  kind = "an even number" if num % 2 == 0 else "an odd number"

  is_prime = num > 1 and all(num % i != 0 for i in range(2, int(num**0.5) + 1))
  prime_text = "a prime number" if is_prime else "not a prime number"

  print(f"{num} is {kind} and {prime_text}.")
