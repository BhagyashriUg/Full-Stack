# count = 0
# PrimeNum = int(input("Enter a Prime Number : "))
# for i in range(1,PrimeNum+1):
#     if PrimeNum%i==0:
#         count += 1
# if count==2:
#     print("Thank You")  
# else:
#     print("Not a Prime Number")

print("Give Range to find Prime Numbers : ")
range1 = int(input("Enter a Range to start from : "))
range2 = int(input("Enter a Range to End Search : "))

for j in range(range1,range2+1):
    countRange = 0
    for k in range(1,range2+1):
        if(j%k == 0):
            countRange += 1
    if countRange==2:
        print(j)