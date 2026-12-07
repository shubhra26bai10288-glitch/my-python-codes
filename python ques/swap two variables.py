#by using third variable

#method1:by taking input from user and for integers 
a=int(input("enter first number"))
b=int(input("enter second number"))
temp=a
a=b
b=temp
print(a,b)

#method 2 :by taking input
a=12
b=13
temp=a
a=b
b=temp
print(a,b)

#method3:with using operations
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b
print(a, b)


#method4:using multiple assisment
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
a, b = b, a
print(a, b)