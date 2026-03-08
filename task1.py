file = open("student info.txt", "w")
file.write("C12\n")
file.write("C23\n")
file.write("C44\n")
file.close()


file = open("student info.txt", "a")
file.write("C55\n")
file.write("C66\n")
file.write("C77\n")
file.write("C88\n")
file.close()


file = open("student info.txt", "r")
for line in file:
    print(line.strip())
file.close()