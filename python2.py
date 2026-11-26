#ITS A NUMBER GUESSING GAME;
#USER ENTER A NUMBER BETWEEN A CERTAIN RANGE AND THEN IF THE RANDOM GENERATED NUMBER AND THE NUMBER INPUTED BY THE
#USER ARE SAME , THEN PRINT A VICTORY MESSAGE 
# AFTER SOME TIME I MADE THE USER TO MAKE THE RANGE OF NUMBER TO BE GUESSED

import random as r

while True:
    choice=input(" INTERESTED IN GUESSING A NUMBER OR NOT \n (y to yes  and n to no) \n").lower()
    if(choice=='y'):
        print("enter the range of number ")
        num1=int(input("enter from first number where the guesing starts "))
        num2=int(input("enter your seconf number to end the guessing series  "))
        if(num1<num2):
             ran1=r.randint(num1,num2)
             user = int(input(" enter any number to guess "))
        elif(num1>num2):
            ran1=r.randint(num2,num1)
            user=int(input("enter any number to guess"))
        elif(num1==num2):
            print("valla panikkum poda")
            ran1=None
            
            

        if(ran1==user):
            print(" you nailed it ")
        elif(ran1<user):
            print("too high ")
            print("the number was",ran1)
        elif(ran1>user):
            print("too low ")
            print("the number was",ran1)
        else: 
            print("\n")
    elif(choice=='n'):
        print(" thank you ")
        break
    else:
        print("invalid choice")
        
    
        
