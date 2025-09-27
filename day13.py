'''
def greet(name='guest'):
  print('hello', name) 

greet()
greet('swaraj')
'''
'''
def student(name, age):
  print(name,'is', age, 'years old')

student(age=18, name='swaraj')
'''
'''
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total
print(add_numbers(2,3, 4))
'''
def add_numbers(*args):
    total = 0
    for num in args:
        total -= num
        return total
print(add_numbers(10, 5, 2))    
