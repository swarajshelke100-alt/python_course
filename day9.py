'''
num = int (input("enter your values"))
if num > 0:
if num % 2 == 0:
    print('positive Even')
else:
    print('positive odd')
 '''
# small project ATM simulator
pin = 1234
balance = 5000

user_pin = int(input("Enter PIN"))

if user_pin == pin :
    amount = int(input("enter amount to withdraw:"))
    if amount <= balance:
     current = balance - amount
     print("withdrawal successful")
     print("Your current Balance is:",current)
    else:
     print("Insucfficient Balance")
else: 
    print("wrong PIN")
 
