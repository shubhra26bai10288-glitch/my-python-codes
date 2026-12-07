#method1
num=int(input("enter a number"))
if num==1:
    print("it is not a prime number")
if num>1:
    for i in range (2,num):        #using for loop (jaha se shuru krna,jaha tk krna)
        if num%i==0:
            print("it is not a prime number")
            break                #jb koi ek divisor miljyega to loop stop kr denge
    else:
            print("it is a prime number")    