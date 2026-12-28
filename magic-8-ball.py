import random

answers = [
    "Yes, definitely!!",
    "without a doubt...",
    "ask again after a cup of chai...",
    "outlook looks very good!!",
    "don't count on it...",
    "my sources say yes.",
    "nope, it's not for you..",
    "yeah, it is for you.."
]

question = input("ask the magic 8-Ball a yes/no question:- ")
print("\nmagic 8-Ball says:-", random.choice(answers))               #if results are disappointing for you,then change the result input strings into positive 
