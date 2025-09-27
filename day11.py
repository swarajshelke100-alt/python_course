'''
# For loops exercise
print("My Name is Swaraj")
for i in range(10):
print("Swaraj ten times")

'''
# This is a guess the number game
import random
secretnumber = random.randint (1 , 20)
print('I am thinking of a number between 1 and 20')
# Ask the player to guess 6 times
# For guesstaken in range (1,6):
print('Take a guess.')
guess =int(input())
if guess < secretnumber:
    print('your guess is too low.')
elif guess > secretnumber :
    print('your guess is too high.')
else: 
    Break #This condition is the correct guess!
if guess == secretnumber:
    print('Good job! you guessed my number in'+ str(guessesTaken) + 'guesses!')
else :
    print('nope. the number I was thinking of was' + str(secretnumber))