#method1: using for loop
#for loop me ending no k liye ek no jyde lete hai mtlb 10 tk print krna h tp 11
n=int(input("enter a number"))
for i in range (1,11):
    print(n,"*",i,"=",n*i)        #operators jo v hote h wo "" me hote h


#method2: using while loop
n=int(input("enter a number"))
i=1
while i<=10:
    print(n,"*",i,"=",n*i)
    i+=1