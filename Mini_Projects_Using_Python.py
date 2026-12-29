"""Number guissing game - computer picks a random nmumber ,user keeps gussing until correct."""
import random
com=random.randint(1,100)
count=0
while True:
    hum=int(input("Guess your number between 1-100 : "))
    if hum==com:
        print(f"Congratulations you have won after {count} wrong guesses !")
        break
    elif hum>com:
        print("Sorry ! wrong guess,go lower⏬")
        count+=1
    elif hum<com:
        print("Sorry ! wrong huess, go highr⏫")
        count+=1
        