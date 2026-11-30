#rock,paper,scissors game

import random

print("welcome to Rock-Paper-Scissors!\n")

print("Winning Rules:")
print("rock vs paper -> paper wins")
print("rock vs scissors -> rock wins")
print("paper vs scissors -> scissors wins\n")

user_score = 0
comp_score = 0
tie = 0
while True:
   print("choose any one:")
   print("1,Rock")
   print("2,paper")
   print("3,scissors")
   print("4,Quit")

   ch = int(input("Enter your choice(1-3):"))

   if ch == 4:
      break

   if ch < 1 or ch > 4:
      print("Invaild choice") 
      continue
   
   print("User choice ==" , ch)

   comp_ch = random.randint(1,3)
   print("comp choice == ",comp_ch)

   if ch == 1 and comp_ch == 1:
     print("Tie")
     tie+=1

   elif ch == 1 and comp_ch == 2:
      print("computer wins")
      comp_score+=1

   elif ch == 1 and comp_ch == 3:
       print("user wins")
       user_score+=1

   elif ch == 2 and comp_ch == 1:
       print("user wins")
       user_score+=1

   elif ch == 2 and comp_ch == 2:
       print("tie")
       tie+=1

   elif ch == 2 and comp_ch == 3:
      print("computer wins")
      comp_score+=1


   elif ch == 3 and comp_ch == 1:
       print("computer wins")
       comp_score+=1

   elif ch == 3 and comp_ch == 2:
       print("user wins")
       user_score+=1

   elif ch == 3 and comp_ch == 3:
       print("tie")
       tie+=1

   print("\nCurrent score:")
   print("User Score:",user_score)
   print("Computer Score:", comp_score)
   print("Tie:", tie)


print("\nFinal Score:")
print("User Score:", user_score)
print("Computer Score:", comp_score)
print("Tie:", tie)


if user_score > comp_score:
    print("User is the Winner!")

elif comp_score > user_score:
    print("Computer is the Winner!")

else:
    print("Match Draw!")

print("Thanks for playing!")