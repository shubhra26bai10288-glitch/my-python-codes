#in interva(kaha se kaha tk orime no print krana h wo)
#by using for loop
lower=int(input("enter lower limit"))         #mtlb kaha se check krna
upper=int(input("enter upper limit"))         #kaha tk ka check krna
for num in range (lower,upper+1):             #range ending num ko include ni krta esliye include krane k liye likhe h
    if num>1:                                 #only positive num
        for i in range(2,num):                #using for loop
            if num%i==0:
                break     
        else:                     #lower limit se upper limit tk k bich ka sb no mil jane k bd rukna h
            print(num)    