# File Handling in Python

# Writing into a file
with open("student.txt", "w") as file:
    file.write("Welcome to Python File Handling")

# Reading from a file
with open("student.txt", "r") as file:
    content = file.read()
    print(content)
