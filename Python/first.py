name = input("Enter Your Name : ")
print("Hello ",name)
UnitsUsed = int(input("Enter Electric Units Consumed : "))
if UnitsUsed>=0 and UnitsUsed<=100:
    Bill = UnitsUsed*3
    print("Your Bill is : ",Bill)
elif UnitsUsed>100 and UnitsUsed<=200:
    Bill = UnitsUsed*5
    print("Your Bill is : ",Bill)
elif UnitsUsed>200 and UnitsUsed<=300:
    Bill = UnitsUsed*7
    print("Your Bill is : ",Bill)
elif UnitsUsed>300:
    Bill = UnitsUsed*10
    print("Your Bill is : ",Bill)
else:
    print("Invalid Units Entered")


