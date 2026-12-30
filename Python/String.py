text = "  Hello Python Programming  "
sample = "python progra mming"
sentence = "Python is easy to learn"
word = "Python123"
numbers = "12345"

print(text.upper())
print(sample.lower())
print(sample.capitalize())
print(sentence.title())
print(sentence.swapcase())
print(sample.casefold())               

print(text.strip())                      
print(text.lstrip())
print(text.rstrip())

print(sentence.find("easy"))
print(sentence.rfind("e"))
print(sentence.index("easy"))
print(sentence.count("e"))
print(sentence.startswith("Python"))
print(sentence.endswith("learn"))

print(sentence.replace("easy", "fun"))
print(sentence.replace("e", "E", 1))

print(sentence.split())
print("red,green,blue".split(","))
print("a-b-c-d".rsplit("-", 2))
print("-".join(["Python", "Java", "C++"]))
print(sentence.partition("is"))
print(sentence.rpartition("e"))

print("Python".isalpha())
print(word.isalnum())
print(numbers.isdigit()) #
print("12345".isnumeric()) #
print("12345".isdecimal())#
print("python".islower())
print("PYTHON".isupper())
print("Hello World".istitle())
print("   ".isspace())
print("Python".isascii())
print("student_name".isidentifier())
print("Hello".isprintable())

print("Python".center(20, "*"))
print("Python".ljust(15, "-"))
print("Python".rjust(15, "-"))
print("42".zfill(5))

print(len(sentence))
print("Hello " + "World")
print("Hi " * 3)
print(sentence[0:6])
print(sentence[::-1])
print(sentence[2])
print("Name: {}, Age: {}".format("Amit", 22))
print(f"Name: {'Amit'}, Age: {22}")
print("A\tB".expandtabs(4))
print("Python".encode())  