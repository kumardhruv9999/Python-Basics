#Starting
print("kumar dhruv")
print("hello world", "earth")
print(23)
print("23+2")
print(23+2)

#Variables
name = "kumar dhruv"
age = 19 
print(name)
print(age)
print("my name is :", name)
print("my age is :", age)

#Types of variables
a = name
b = age
print(a)
print(b)
name = "elonmusk"
elonmusk = True
print (elonmusk)
print(type(name))
print(type(age))
a = (5.02)
print(type(a))

#Booloean 
age = 19
old = False
a = None
print(type(age))
print(type(a))
print(type(old))

#Sum and multiply
a = 5
b = 2
sum = a + b
print(sum)
a = 100
b = 20
multiply = a * b
print(multiply)

# print("i am comments")
# Arithmetic operatoers
a = 10
b = 5
print(a / b) #gets us in float value always
print(a % b) #gets us reminder
print(a // b) #gets us quotient
print(a ** b) #gets us powwer a^b

#relational operators
a = 50
b = 25
print(a > b)
print(a < b)
print(a == b)
print(a <= b)
print(a >= b)
print(a != b)

#assignment opertors
num = 10
num *=5
print("value of num is : ", num)

#logical operators
a = 50
b = 20
print(not(a > b))
print(not(a < b))
val1 = True
val2 = False
print("ans of val : ", val1 and val2)
print("ans of val : ",not(val1 and val2))
print("ans of val : ", val1 or val2)
print("or operator : ", (a == b) or (a > b))
name = input("enter your name : ")
print("welcome", name)

# PRACTICE QUESTIONS
# question 1
first = int(input("enter 1st number : "))
second = int(input("enter 2nd number : "))
print("sum of numbers : ", int(first) + int(second))

# question 2
side = float(input("enter the sides of an square :"))
print("area = ", side * side)

# question 3
a = float(input("enter the 1st number : "))
b = float(input("enter the 2nd number :"))
print("average = ",(a + b)/2)

# question 4
a = int(input("1st number : "))
b = int(input("2nd number : "))
print(a >= b)