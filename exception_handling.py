# EXCEPTION HANDLING IN PYTHON

# 1. Try and Except
try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")


# 2. Multiple Exceptions
try:
    num = int(input("Enter a number: "))
    print("Number:", num)

except ValueError:
    print("Error: Please enter a valid number")


# 3. Finally Block
try:
    print("This is the try block")

except Exception:
    print("An error occurred")

finally:
    print("Finally block executed")


# 4. Raising an Exception
try:
    age = 15

    if age < 18:
        raise ValueError("Age must be 18 or above")

except ValueError as e:
    print("Error:", e)
