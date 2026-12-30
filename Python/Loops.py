"""There is not do while loop but we can add the true or 1 so the loop will run but the 
condition will be given below to check"""

while True:
    PositiveNum = int(input("Enter a Positive Number : "))
    if PositiveNum>0:
        print("Thank You For Entering Positive Number")
        break
    elif PositiveNum==0:
        print("0 is Not Positive")    
    else:
        print("Negative Number entered")

#Table Printing
a = int(input("Enter Number You Want to Print Table of : "))
i=1
while i<=10:
    sum = a*i
    print(a," * ",i," = ",sum)
    i += 1