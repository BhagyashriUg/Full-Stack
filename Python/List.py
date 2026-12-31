numbers = [40, 10, 30, 20, 10]

print("List Printing : ",numbers)

numbers.append(50)
print("After Append : ",numbers)

numbers.extend([60, 70])#
print("Extend : ",numbers)

numbers.insert(1, 15)#index and number to insert
print("Insert : ",numbers)

numbers.remove(10)
print("Remove : ",numbers)

removed = numbers.pop()
print("Numbers after pop : ",numbers)
print("Removed after pop : ",removed)

numbers_copy = numbers.copy()
# numbers_copy.clear()
print("Numbers copy : ",numbers_copy)

print(numbers.index(30))#index of element
print(numbers.count(10))
print(20 in numbers)
print(100 not in numbers)

numbers.sort()
print("Sorting : ",numbers)

numbers.sort(reverse=True)
print("Reverse Sorting : ",numbers)

numbers.reverse()
print("Reverse : ",numbers)

new_numbers = numbers.copy()
print(new_numbers)

print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))
print(sorted(numbers))
print(list(reversed(numbers)))

print(numbers[:3])#0-2
print(numbers[-3:])#-3-4
print(numbers[1:4])
print(numbers[::2])#steps increment or decrement
print(numbers[::-1])

for item in numbers:
    print(item)

squares = [x * x for x in range(1, 6)]
print(squares)

evens = [x for x in range(1, 21) if x % 2 == 0]
print(evens)

values = [1, 2, 2, 3, 4, 4, 5]
unique_values = list(dict.fromkeys(values))
print(values)
print(unique_values)

print([1, 2] + [3, 4])
print([1, 2] * 3)

a, b, c = [100, 200, 300]
print(a, b, c)

fruits = ["apple", "banana", "mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

prices = [20, 30, 40]
print(list(zip(fruits, prices)))

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix)
print(matrix[0])
print(matrix[1][2])

for row in matrix:
    for value in row:
        print(value,end=" ")
    print()

message = "Python is powerful"
words  = message.split()
print(words)
print(" ".join(words))