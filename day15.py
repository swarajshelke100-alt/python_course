#Concatinate two string
s1 = 'hello' 
s2 = "world"

print(s1 +' '+ s2)
#Indexing and slicing
tital = "Python"
print(tital[0]) #p
print(tital[-1])#n
print(tital[0:3]) #python
print(tital[::-1])

#---------------------------------

msg = 'python programming'
print(msg.upper())
print(msg.lower())
print(msg.strip()) #It's remove unwanted spaces
print(msg.replace('python','java'))
print(msg.split())
#-----------------------

name = 'Swaraj'
age = 18
print('My name is {} and I am {} years old'.format(name, age))
