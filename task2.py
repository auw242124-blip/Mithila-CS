file = open("students.csv", "r")
next(file)  # skip header

for line in file:
    data = line.strip().split(",")
    name = data[0]
    section = data[1]
    age = data[2]
    print(f"{name} is in section {section}, her age is {age}")

file.close()