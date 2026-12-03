import json

student = {
    "id": 1,
    "name": "Deeksha",
    "age": 20,
    "course": "AIDS"
}

# Writing JSON data
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

# Reading JSON data
with open("student.json", "r") as file:
    data = json.load(file)

print(data)
print("Student Name:", data["name"])
