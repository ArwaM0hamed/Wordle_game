import random

file=open("words.txt","r")
words=file.read().splitlines()
randword=random.choice(words)
print(randword)