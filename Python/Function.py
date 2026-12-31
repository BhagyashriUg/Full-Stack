def Add(a,b):
    print("Addition is : ",a+b)
def Sub(a,b):
    print("Subtraction is : ",a-b)
def Mul(a,b):
    print("Multiplication is : ",a*b)
def Div(a,b):
    print("Division is : ",a/b)

a = int(input("Enter Number 1 : "))
b = int(input("Enter Number 2 : "))
option = 1
while option!="0":
    change = input("Do You Want to Change the Number :(a or b or (1 if No) : ")
    if change=="a":
        a = int(input("Enter New value of a : "))
    elif change=="b":
        b = int(input("Enter New value of b : "))
    option = input("Enter Operation You want to Perform (0 to Exit): ")
    match option:
        case "+":
            Add(a,b)
        case "-":
            Sub(a,b)
        case "*":
            Mul(a,b)
        case "/":
            Div(a,b)
        case "0":
            print("Thank You")
        case _:
            print("Not a Option")
