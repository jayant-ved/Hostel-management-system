# Hostel Management System

students = []

# Function to add student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    room = input("Enter room number: ")
    fee_paid = float(input("Enter fee paid: "))
    
    student = {
        "name": name,
        "roll": roll,
        "room": room,
        "fee_paid": fee_paid
    }
    
    students.append(student)
    print("✅ Student added successfully!\n")

# Function to view all students
def view_students():
    if not students:
        print("No student records found.\n")
        return
    
    print("\n--- Student Records ---")
    for s in students:
        print("Name:", s["name"])
        print("Roll:", s["roll"])
        print("Room:", s["room"])
        print("Fee Paid:", s["fee_paid"])
        print("----------------------")
    print()

# Function to search student
def search_student():
    roll = input("Enter roll number to search: ")
    found = False
    
    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found:")
            print(s)
            found = True
            break
    
    if not found:
        print("❌ Student not found.\n")

# Function to update fee
def update_fee():
    roll = input("Enter roll number: ")
    
    for s in students:
        if s["roll"] == roll:
            extra = float(input("Enter additional fee paid: "))
            s["fee_paid"] += extra
            print("✅ Fee updated.\n")
            return
    
    print("❌ Student not found.\n")

# Function to calculate due fee
def calculate_due():
    total_fee = 50000 # example yearly fee
    roll = input("Enter roll number: ")
    
    for s in students:
        if s["roll"] == roll:
            due = total_fee - s["fee_paid"]
            print("Remaining Fee:", due)
            return
    
    print("❌ Student not found.\n")

# Main menu
while True:
    print("====== Hostel Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Fee")
    print("5. Calculate Due Fee")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_fee()
    elif choice == "5":
        calculate_due()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!\n")
