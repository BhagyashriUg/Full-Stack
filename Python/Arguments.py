#Arguments
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    print("Total : ",total)
add_numbers(10,20)
add_numbers(10,20,30)
add_numbers(5,10,15,20)

#Keyword Arguments
def display_details(**kwargs):
    for key,value in kwargs.items():
        print(key," : ",value)
display_details(name="Bhagyashri",age=21,city="Nashik")


#Mixed Arguments
def student_details(*args,**kwargs):
    print("Subjects : ")
    for subject in args:
        print(subject)
    print("Student Information : ")
    for key,value in kwargs.items():
        print(key," : ",value)
student_details("Python","Java","C++",name="Bhagyashri",age=21)