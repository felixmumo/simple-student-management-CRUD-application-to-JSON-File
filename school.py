import json
import os

FILE_NAME = "students.json"

# Ensure file exists and is initialized
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

print("=======Welcome to the school management system========")
print("1. Add student")
print("2. View students")
print("3. Update student")
print("4. Delete student")

option = int(input("Enter your option: "))

if option == 1:
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = input("Enter student grade: ")

    student = {"name": name, "age": age, "grade": grade}

    data = load_data()
    data.append(student)
    save_data(data)

    print("Student added successfully!")

elif option == 2:
    data = load_data()
    
    if not data:
        print("No students found.")
    else:
        for student in data:
            print(student)

elif option == 3:
    name = input("Enter student name to update: ")
    data = load_data()

    for student in data:
        if student["name"] == name:
            student["age"] = int(input("Enter new age: "))
            student["grade"] = input("Enter new grade: ")

            save_data(data)
            print("Student updated successfully!")
            break
    else:
        print("Student not found!")

elif option == 4:
    name = input("Enter student name to delete: ")
    data = load_data()

    for student in data:
        if student["name"] == name:
            data.remove(student)
            save_data(data)
            print("Student deleted successfully!")
            break
    else:
        print("Student not found!")

else:
    print("Invalid option!")