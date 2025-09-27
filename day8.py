'''
age = int(input("enter your age:"))
if age >= 18:
    print("your are eligible to vote.")
else:
    print("your are not eligible to vote.")
'''
    #if-elif-else statement

name = input("enter your name:")
marks = int(input("enter your marks:"))
if marks >= 90:
        grade = 'A'
        print("congratulations", name, "! You have secured grade", grade)
elif marks >= 80: 
        grade = 'B'
        print("congratulations", name, "! you have secured grade", grade)
elif marks >= 70:
        grade = 'C'
        print("congratulations",name, " ! You have secured grade",grade)
else:
        grade = 'D'
        print ("sorry", name," ! you have secured grade",grade)
