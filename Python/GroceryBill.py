'''grocery quantity amount discount amout Bill generation'''
def Bill(*args):
    print("\n---------------------Your Bill---------------------")
    total_amt = 0
    for item,quantity,price in cart:
        total = quantity*price
        Discount = 10
        DiscountAmt = (Discount/100)*total
        FinalAmt = total-DiscountAmt
        print("Item : ",item ," | Quantity : ",quantity," | Price : ",price,"*",quantity ,"=",price*quantity, "| Discount Price : ",FinalAmt);

        total_amt += FinalAmt
    
    print("Your Final Bill Amount is : ",total_amt)

print("Available Items in Grocery are : ")
Groceries = [
    [1,"Milk",30],
    [2,"Maggie",60],
    [3,"Bread",40],
    [4,"Toast",25],
    [5,"Biscuit",80],
    [6,"Chocolate",20]
]
print("Index\tItem\tPrice")
for i in Groceries:
    print(i[0],"\t",i[1],"->",i[2])
select = 1 
cart = []
while select!=0:
    select = int(input("Enter Item index [0:Exit]: "))

    if select==0:
        break

    found = False
    for g in Groceries:

        if g[0] == select:
            found = True
            item = g[1]
            price = g[2]
            break
    if not found:
        print("Item not Availabel")
        continue
    quantity = int(input("Enter Quantitty : "))
    cart.append([item,quantity,price])

Bill(cart)