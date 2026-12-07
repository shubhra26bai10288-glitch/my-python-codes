#method1: using for loop
num=int(input("enter a number"))
fact=1
if num<0:
    print("factorial of 0 does not exist ")
if num==0:
    print("factorial of 0 is",1)
if num>0:
    for i in range (1,num+1):
        fact=fact*i
print("factorial of giver number is",fact)


#method2:using recursion
def fact(a):
    if a==0:
        return 1
    else:
        return((a)*fact(a-1))
num=int(input("enter a number"))
result=fact(num)
print("factorial of the giver number is",result)