# PYTHON FUNCTIONS TASK
# Author: Deekshitha Punuru

# 1. Simple Function
def greet():
    print("Welcome to Python Functions")

greet()


# 2. Function with Parameters
def add(a, b):
    print("Addition:", a + b)

add(10, 20)


# 3. Function with Return Value
def square(n):
    return n * n

result = square(5)
print("Square:", result)


# 4. Lambda Function
multiply = lambda a, b: a * b

print("Multiplication:", multiply(5, 4))


# 5. List Comprehension
numbers = [1, 2, 3, 4, 5]

squares = [x*x for x in numbers]

print("Squares:", squares)
