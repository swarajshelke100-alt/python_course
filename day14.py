number = [[1,2,3],[4,5,6],[7,8,9]]
print("Nested List:",number[1][2])
numbers = [1,2,3,4,5]
squares = [x*x for x in numbers]
print(squares) # [1,4,9,16,25]
#-------------------------------------------------

student = ['Swaraj','Krupesh','Rushikesh','Makarand','Alan','Elon']
print("Our  orginal List is:",student)
student.append('Ishwar')
print("Append List:",student)

student.sort()
print("Sorted list:",student)
student.reverse()
print("Reverse list:",student)

student.extend(['Shivam','Omkar','Niraj'])
print("Extended List:",student)
