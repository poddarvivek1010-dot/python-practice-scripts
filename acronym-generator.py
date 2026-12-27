phrase = input("enter a phrase:- ").strip()
words = phrase.split()
acronym = "".join(word[0].upper() for word in words)

print(f"acronym:- {acronym}")    #try to create an acronym based on your name - it'll be fun  :)
