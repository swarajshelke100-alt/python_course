#loop

#while loop (Number guessing game)

secret = 7
guess = 0 

while guess != secret:
    guess = int(input("guess the number ( 1 to 10):"))
    if guess == secret:
        print("coreect! you Guessed it.")
    else:
        print("Try again")