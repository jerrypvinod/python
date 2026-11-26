# this is a simpele game of roll the dice 
#genearting any random numbers as in real life
# ask the user whether to roll the dice or not
# if yessenter y for yes AND n for a NO
# in case of any other inputs : the program must exit
import random as r

while True:


    choice =input("enter your choice (y/n)" ).lower()
    if choice=='y':
        die1=r.randint(1,6)
        die2=r.randint(1,6)
        print({die1,die2})
    elif choice =='n':
        print("thankyou for palying")
        break   
    else:
        print(" invalid statement ")
