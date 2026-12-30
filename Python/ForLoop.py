print("Simple For Loop : ")
for i in range(5):
    print(i)

print("For Loop using range : ")
for  j in range(3,5):
    print(j)

print("For using range and increment/decrement")
print("Increment by 2 : ")
for k in range(0,7,2):
    print(k)

print("Decrement by 1")
for l in range(5,0,-1):
    print(l)


Num = int(input("Enter Number You want to print table of : "))
for m in range (1,11):
    print(Num ," * ", m ," = ",Num*m)
