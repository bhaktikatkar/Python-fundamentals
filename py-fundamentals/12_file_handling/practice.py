

# Q1. Create a text file and write student details into it.
with open("student.txt", "w") as file:
    file.write("Name: Bhakti\n")
    file.write("Branch: Robotics and AI\n")
    file.write("Minor: Data Science\n")

#========================================================================================
# Q2. Read and display the contents of the file.
with open("student.txt", "r") as file:
    print(file.read())

#========================================================================================
# Q3. Append new information to the existing file.
with open("student.txt", "a") as file:
    file.write("Skills: Python and SQL\n")

with open("student.txt", "r") as file:
    print(file.read())

#=======================================================================================
# Q4. Count the number of words, lines and characters in a file.
with open("student.txt", "r") as file:
    data = file.read()

    print("Total words:", len(data.split()))
    print("Total lines:", len(data.splitlines()))
    print("Total characters:", len(data))

#============================================================================================
# Q6. Count the number of characters in a file.

with open("student.txt", "r") as file:
    data = file.read()
    print("Total characters:", len(data))