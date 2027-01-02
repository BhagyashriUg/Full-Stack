def login_required(func):
    def wrapper(*args):
        username = input("Enter Username : ")
        if username == "admin":
            print("Login Successful")
            return func(*args)
        else:
            print("Access Denied. Please Login First.")
    return wrapper

def show_message(func):
    def wrapper(*args):
        print("Welcome to our shopping application")
        result = func(*args)
        print("Thank You for visiting")
        return result
    return wrapper

@show_message
@login_required
def purchase_product(product,price):
    print("Product : ",product)
    print("Price : ",price)
    quantity = int(input("Enter quantity : "))

    

    total = price * quantity
    print("Total amount : ",total)

    return total

amount = purchase_product("Laptop",45000)
if amount is not None:
    print("Your order total is : ",amount)