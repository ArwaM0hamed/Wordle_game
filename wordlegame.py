import random
from colorama import Fore,Style

grid=[["","","","",""],
      ["","","","",""],
      ["","","","",""],
      ["","","","",""],
      ["","","","",""],
      ["","","","",""]]
guess_count=6
file=open("words.txt","r")
words=file.read().splitlines()
randword=random.choice(words).lower()
file.close
print(randword)
while(guess_count>0):
 user_guess=input("Enter your word ").lower()
 if len(user_guess)>5:
    print("too short")
    continue
 if len(user_guess)<5:
    print("too long")
    continue
 if user_guess==randword:
    print("correct Guess")
    break
 else:
    userwords=[]
    for i in range(5):
        if user_guess[i]==randword[i]:
            userwords.append(Fore.GREEN+user_guess[i]+Style.RESET_ALL)
        elif user_guess[i] in randword:
             userwords.append(Fore.YELLOW+user_guess[i]+Style.RESET_ALL)
        else:
            userwords.append(Fore.CYAN+user_guess[i]+Style.RESET_ALL) 
    print(" ".join(userwords)) 
    guess_count-=1
else:
    print("You lost! The word was:", randword)




    






