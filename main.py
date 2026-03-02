import random

Answer = random.randint(1, 100)
UserInput = 0
Attempt = 0

while UserInput != Answer:


   print ("--== Let’s Play Guess the Number Game ==--")
   print ("--== I have chosen a number between 1 and 100. Can you guess it? ==--")
   Attempt += 1

   UserInput = int(input())

   if UserInput < Answer:
        print ("Too low, try again!")

   elif UserInput > Answer:
        print ("Too high, try again!")

else:
   print("Congratulations! You've guessed the number in " + str(Attempt) + " attempts.")


