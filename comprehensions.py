# Python comprehensions - learning examples

# 1. List comprehension
squares = [n ** 2 for n in range(1, 6)]
print("Squares:", squares)

# 2. List comprehension with a condition
even_numbers = [n for n in range(1, 11) if n % 2 == 0]
print("Even numbers:", even_numbers)

# 3. List comprehension with if-else
labels = ["Even" if n % 2 == 0 else "Odd" for n in range(1, 6)]
print("Labels:", labels)

# 4. Dictionary comprehension
marks = {"Aravind": 85, "Ravi": 30, "Sai": 75}
passed = {name: mark for name, mark in marks.items() if mark >= 35}
print("Passed students:", passed)

# 5. Set comprehension
numbers = [1, 2, 2, 3, 3, 4]
unique_squares = {n ** 2 for n in numbers}
print("Unique squares:", unique_squares)

# 6. Generator expression
cubes = (n ** 3 for n in range(1, 6))
print("Cubes:", list(cubes))

# 7. Nested comprehension
pairs = [(i, j) for i in range(1, 3) for j in range(1, 4)]
print("Pairs:", pairs)
