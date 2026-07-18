import random
Range = int(input("Enter the range of the number you want to guess : "))
num = random.randint(1,Range)
guess = int(input("enter the number :"))

while(True):
    if (guess == "quit"):
        print("u have quited the game....")
        break
    if(guess == num):
        print(" HURRAH!!,,,You guessed the number")
        break
    elif(guess < num):
        guess = int(input("Too low,enter the number :"))
    else:
        guess = int(input("Too high,enter the number :"))
