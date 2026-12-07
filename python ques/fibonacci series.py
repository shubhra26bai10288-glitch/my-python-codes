#fibonacci no=sum of last 2 numbers ex:1,2,3,5,8....
#method1:
a=0
b=1
num=int(input("enter a number"))
if num==1:
    print(a)
else:
    print(a) 
    print(b)   
    for i in range (1,num+1):
        c=a+b
        a=b
        b=c
        print(c)