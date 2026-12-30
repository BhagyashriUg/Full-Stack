FibonacciNum = int(input("Enter a Range for Fibonacci Series : "))
Num1 = 0
Num2 = 1
for i in range(1,FibonacciNum+1):
    print(Num1)
    Increment = Num1+Num2
    Num1 = Num2
    Num2 = Increment

    