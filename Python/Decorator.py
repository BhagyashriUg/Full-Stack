def my_decorator(func):
    def wrapper():
        print("Before Function runs")
        func()
        print("After Function runs")
    return wrapper  #returns entire code inside wrapper 
@my_decorator       

#applies decorator to the function below
def say_hello():
    print("Hello!")
say_hello()
