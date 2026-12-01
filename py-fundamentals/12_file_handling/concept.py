# Day 12 - File Handling in Python

# 1. Creating and writing to a file
file = open("sample.txt", "w")
file.write("Hello Python!\n")
file.write("Learning File Handling")
file.close()

#======================================================================================
# 2. Reading a file
file = open("sample.txt", "r")
print(file.read())
file.close()

#==============================================================================================
# 3. Reading the first five characters
file = open("sample.txt", "r")
print(file.read(5))
file.close()

#=====================================================================================
# 4. Reading a single line
file = open("sample.txt", "r")
print(file.readline())
file.close()

#=========================================================================================================
# 5. Reading all lines as a list
file = open("sample.txt", "r")
print(file.readlines())
file.close()

#================================================================================================
# 6. Appending content to a file
file = open("sample.txt", "a")
file.write("\nLearning Data Science")
file.close()

#=========================================================================================================
# 7. Using the with statement
with open("sample.txt", "r") as file:
    print(file.read())

#============================================================================================================
# 8. Reading a file using a loop
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())

#=================================================================================================================
# 9. Writing multiple lines
students = ["Bhakti\n", "Shruti\n", "Abhi\n"]

with open("students.txt", "w") as file:
    file.writelines(students)

#====================================================================================================
# 10. Counting words in a file
with open("sample.txt", "r") as file:
    data = file.read()
    words = data.split()
    print("Total words:", len(words))

#=============================================================================================================
# 11. Counting lines in a file
with open("sample.txt", "r") as file:
    lines = file.readlines()
    print("Total lines:", len(lines))

#====================================================================================================================
# 12. Checking whether a file exists
import os

if os.path.exists("sample.txt"):
    print("File exists")
else:
    print("File does not exist")

#============================================================================================
# 13. Creating a CSV file
import csv

with open("marks.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Bhakti", 95])
    writer.writerow(["Shruti", 89])
    writer.writerow(["Abhi", 85])

#=======================================================================================================================
# 14. Reading a CSV file
with open("marks.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)