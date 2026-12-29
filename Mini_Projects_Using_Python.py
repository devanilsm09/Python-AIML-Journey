"""Number guissing game - computer picks a random nmumber ,user keeps gussing until correct."""

import random
com =random.randint(1,100)
tries=0
while True:
    tries+=1
    hum=int(input("Guess the number between 1 - 100 : "))
    if com==hum:
        print(f"Congratularion🎉 you have won in {tries} tries !")
        break
    elif hum>com:
        print("Sorry ! wrong guess,go lower⏬")
    elif hum<com:
        print("Sorry ! wrong huess, go highr⏫")

