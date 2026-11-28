# Lists
fruits = ["apple", "banana", "mango"]

print(fruits)
print(fruits[0])
print(fruits[1])

# comon list opeartions

fruits = ["apple", "banana", "mango"]

# Add an element
fruits.append("orange")
print(fruits)

# Insert an element
fruits.insert(1, "grapes")
print(fruits)

# Remove an element
fruits.remove("banana")
print(fruits)

# Remove last element
fruits.pop()
print(fruits)

# Find length
print(len(fruits))

# Sort list
fruits.sort()
print(fruits)

# List slicing 
numbers = [10, 20, 30, 40, 50]

print(numbers[0:3])
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])

# List comprehension
numbers = [1, 2, 3, 4, 5, 6]

even = [x for x in numbers if x % 2 == 0]

print(even)

# Tuple
colors = ("red", "blue", "green")

print(colors)
print(colors[0])
print(colors[1])

# common tuple
numbers = (10, 20, 30, 20, 40)

# Find length
print(len(numbers))

# Count occurrences
print(numbers.count(20))

# Find index
print(numbers.index(30))

# Check element
print(20 in numbers)

# Access element
print(numbers[0])

# Tuple unpacking 
student = ("Thammi", 19, "AI")

name, age, course = student

print(name)
print(age)
print(course)

# single Element tuple
a = (10)

b = (10,)

print(type(a))
print(type(b))

# set
fruits = {"apple", "banana", "mango", "apple"}

print(fruits)

# common set 
numbers = {10, 20, 30}

# Add element
numbers.add(40)
print(numbers)

# Remove element
numbers.remove(20)
print(numbers)

# Check element
print(10 in numbers)

# Find length
print(len(numbers))

# Dictionary 
student = {
    "name": "Thammi",
    "age": 19,
    "course": "AI"
}

print(student)
print(student["name"])
print(student["age"])

# Nested Dictionary 
students = {
    "student1": {
        "name": "Thammi",
        "age": 19,
        "course": "CSE"
    },
    "student2": {
        "name": "Nency",
        "age": 24,
        "course": " AI"
    }
}

print(students)

