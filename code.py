students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    room = input("Enter room number: ")
    fee_paid = float(input("Enter fee paid: "))
    
    students.append({
        "name": name,
        "roll": roll,
        "room": room,
        "fee_paid": fee_paid
    })
    print("Student added successfully!\n")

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

def search_student():
    roll = input("Enter roll number to search: ")
    
    for s in students:
        if s["roll"] == roll:
            print("\nStudent Found:")
            print(s)
            return
    
    print("Student not found.\n")

def update_fee():
    roll = input("Enter roll number: ")
    
    for s in students:
        if s["roll"] == roll:
            s["fee_paid"] += float(input("Enter additional fee paid: "))
            print("Fee updated.\n")
            return
    
    print("Student not found.\n")

def calculate_due():
    total_fee = 50000
    roll = input("Enter roll number: ")
    
    for s in students:
        if s["roll"] == roll:
            print("Remaining Fee:", total_fee - s["fee_paid"])
            return
    
    print("Student not found.\n")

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
