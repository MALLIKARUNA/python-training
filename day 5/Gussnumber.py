import random
number=random.randint(1,100)
attemps =0
user_choice=0
while number!=user_choice:
 user_choice=int(input("enter the number "))

 attemps+=1
 if user_choice>number:
       print("to high number")
 elif user_choice<number:
       print("to low number")
else :
   print("you have geuss the number after ",attemps)