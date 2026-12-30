"""Number guissing game - computer picks a random nmumber ,user keeps gussing until correct."""

# import random
# com =random.randint(1,100)
# tries=0
# while True:
#     tries+=1
#     hum=int(input("Guess the number between 1 - 100 : "))
#     if com==hum:
#         print(f"Congratularion🎉 you have won in {tries} tries !")
#         break
#     elif hum>com:
#         print("Sorry ! wrong guess,go lower⏬")
#     elif hum<com:
#         print("Sorry ! wrong huess, go highr⏫")

# import random
# chices=["stone","paper","scissor"]


"""Stone, Paper, Scissors Game using Python"""

import random
options=["stone","paper","scissors"]
user_score=0
computer_score=0
while True: 
    com=random.choice(options)
    user=input("\nEnter stone,paper or scissors : ").lower().strip()
    if user not in options:
        print("Invalid choice! Try again.")
        continue
    print (f"Your choice : {user}")
    print(f"Computer's choice : {com}")
    if com==user:
        print("It's a draw! ")
    elif (user=="stone" and com =="scissors") or (user=="paper" and com =="stone") or (user=="scissors" and com =="paper"):
        print("Congratulations you win !")
        user_score+=1
    else:
        print ("Computer wins !")
        computer_score+=1
    play_again=input("\n Do you want to play again : ").strip().lower()
    if play_again !="yes":
        print(f"Computer's score : {computer_score}")
        print(f"Your score : {user_score}")
        print("\n\tThank you for playing !")
        break