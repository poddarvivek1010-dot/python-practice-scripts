ext = input("enter a word or sentence:- ")
vowels = 0
consonants = 0

for char in text.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print(f"\n<<< vowels:- {vowels} >>> <<< consonants: {consonants} >>>")
