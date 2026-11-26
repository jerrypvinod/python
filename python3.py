#, THIS GAME IS TO MAKE THE PREDICTIONS AND CHECK THE USERS ITSELF WEHETHER IT IS RIGHT OR WRONG

import random as r

while(True):
    print("think of a number between 0 and 10 ")
    print("you should check yourself with the computer predicted")

    predicted =r.randint(0,10)
    userschoioce =input("enter yes if you predicted in your mind and no if you have not predicted in ypur mind").lower()
    if(userschoioce =='yes'):
        print("the random number predicted by the computer is ")
        print(predicted)
    elif(userschoioce =='no'):
        print(" PROGARM EXITING")
        break
    else:
        print("invalid input")

