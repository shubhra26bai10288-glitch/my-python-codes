#armstrong number=is a number that is equal to the sum of its digits ,each raised to the power of the total number of digit
#ex:153=1**3+5**3+3**3=1+125+27=153
#method1:
num=int(input("enter a number here"))
sum=0
temp=num
while temp>0:
    digit=temp%10
    cube=digit**3
    sum=sum+cube
    temp//=10      #fd=floor division
if sum==num:
    print("it is an armstrong number")
else:
    print("it is not an armstrong")