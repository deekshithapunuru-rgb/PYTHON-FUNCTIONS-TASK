import csv

# Writing data into CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["ID", "Name", "Age"])
    writer.writerow([1, "Deeksha", 20])
    writer.writerow([2, "Priya", 21])
    writer.writerow([3, "Rahul", 19])

# Reading data from CSV file
with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
