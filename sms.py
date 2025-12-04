students = [] 

def add_student():
    name = input("Enter student name: ")

    while True:
        age = input("Enter student age: ")
        if age.isdigit() and int(age) >= 0:
            age = int(age)
            break
        print("Invalid age! Must be 0 or more.")

    while True:
        marks = input("Enter student marks: ")
        if marks.replace('.', '', 1).isdigit() and float(marks) >= 0:
            marks = float(marks)
            break
        print("Invalid marks! Must be 0 or more.")

    students.append({"name": name, "age": age, "marks": marks})
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found.")
        return
    for s in students:
       print("Name:", s["name"], "| Age:", s["age"], "| Marks:", s["marks"])

def search_student():
    name = input("Enter name to search: ")
    for s in students:
        if s["name"].lower() == name.lower():
            print(f"Found -> Name: {s['name']}, Age: {s['age']}, Marks: {s['marks']}\n")
            return
    print("Student not found.\n")

def update_marks():
    name = input("Enter name to update marks: ")
    for s in students:
        if s["name"].lower() == name.lower():
            while True:
                marks = input("Enter new marks: ")
                if marks.replace('.', '', 1).isdigit() and float(marks) >= 0:
                    s["marks"] = float(marks)
                    print("Marks updated successfully!\n")
                    return
                print("Invalid marks! Must be 0 or more.")
    print("Student not found.\n")

while True:
    print("---- STUDENT MANAGEMENT ----")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student by Name")
    print("4. Update Student Marks")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1-5.\n")
