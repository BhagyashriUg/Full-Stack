nationality = int(input("Are You Indian : 1. YES 2. NO : "))
if nationality==1:
    age = int(input("Enter Your Age : "))
    if age<18:
        print("You Are Not Eligible to Vote")
    else:
        print("You can Vote")
elif nationality==2:
    print("Your Are not Indian You Cannot Vote")
else:
    print("Invalid Choice")