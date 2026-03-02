from datetime import datetime

# -------------------------
# 1. Missions
# -------------------------
missions = ["agent", "director", "OM", "assistant"]

# -------------------------
# 2. Employees
# -------------------------
employees = []

# Function to add an employee
def add_employee(emp_id, name, salary, mission):
    if mission not in missions:
        print(f"Error: Invalid mission. Choose from {missions}")
        return
    employee = {
        "id": emp_id,
        "name": name,
        "salary": salary,
        "mission": mission
    }
    employees.append(employee)
    print(f"Employee '{name}' added successfully!")

# Function to remove an employee
def remove_employee(emp_id):
    global employees
    employees = [e for e in employees if e["id"] != emp_id]
    print(f"Employee ID {emp_id} removed successfully.")

# Function to display an employee
def show_employee(emp_id):
    for e in employees:
        if e["id"] == emp_id:
            print(e)
            return
    print("Employee not found!")

# Function to display all employees
def display_employees():
    if not employees:
        print("No employees added yet.")
    for e in employees:
        print(e)

# Function to search by name
def search_employee_by_name(name):
    for e in employees:
        if e["name"].lower() == name.lower():
            return e
    print("Employee not found!")
    return None

# Function to search by mission
def search_employee_by_mission(mission):
    results = [e for e in employees if e["mission"] == mission]
    if not results:
        print(f"No employees with mission '{mission}' found.")
    return results

# -------------------------
# 3. Shifts
# -------------------------
shifts = []

# Function to assign a shift to an employee
def assign_shift(shift_id, emp_id, start_date_str, end_date_str, location):
    employee = search_employee_by_id(emp_id)
    if not employee:
        print("Cannot assign shift: Employee does not exist.")
        return
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
    end_date = datetime.strptime(end_date_str, "%Y-%m-%d")
    shift = {
        "id": shift_id,
        "employee_id": emp_id,
        "employee_name": employee["name"],
        "start_date": start_date,
        "end_date": end_date,
        "location": location
    }
    shifts.append(shift)
    print(f"Shift ID {shift_id} assigned to {employee['name']} successfully!")

# Helper to find employee by ID
def search_employee_by_id(emp_id):
    for e in employees:
        if e["id"] == emp_id:
            return e
    return None

# Function to cancel a shift
def cancel_shift(shift_id):
    global shifts
    shifts = [s for s in shifts if s["id"] != shift_id]
    print(f"Shift ID {shift_id} canceled successfully.")

# Function to display a shift
def show_shift(shift_id):
    for s in shifts:
        if s["id"] == shift_id:
            print({
                "id": s["id"],
                "employee_name": s["employee_name"],
                "start_date": s["start_date"].strftime("%Y-%m-%d"),
                "end_date": s["end_date"].strftime("%Y-%m-%d"),
                "location": s["location"]
            })
            return
    print("Shift not found!")

# Function to count shifts for an employee
def count_shifts_for_employee(emp_id):
    total = sum(1 for s in shifts if s["employee_id"] == emp_id)
    print(f"Employee ID {emp_id} has {total} shift(s).")
    return total

# Function to display all shifts in progress
def display_all_shifts():
    if not shifts:
        print("No shifts assigned yet.")
    today = datetime.today()
    for s in shifts:
        if s["start_date"] <= today <= s["end_date"]:
            print({
                "id": s["id"],
                "employee_name": s["employee_name"],
                "start_date": s["start_date"].strftime("%Y-%m-%d"),
                "end_date": s["end_date"].strftime("%Y-%m-%d"),
                "location": s["location"]
            })

# Function to count the number of shift days in a month
def count_shift_days(month, year):
    total_days = 0
    for s in shifts:
        start = s["start_date"]
        end = s["end_date"]
        # Adjust start and end dates if they are not in the same month
        if start.year == year and start.month == month:
            start_day = start.day
        else:
            start_day = 1
        if end.year == year and end.month == month:
            end_day = end.day
        elif end.year == year and end.month != month:
            end_day = 30  # Approximate for simplicity
        else:
            continue
        total_days += (end_day - start_day + 1)
    print(f"Total shift days in {month}/{year}: {total_days}")
    return total_days

# -------------------------
# 4. Menu
# -------------------------
def menu():
    while True:
        print("\n--- Employee & Shift Management ---")
        print("1. Add Employee")
        print("2. Remove Employee")
        print("3. Show Employee")
        print("4. Display All Employees")
        print("5. Search Employee by Name")
        print("6. Search Employees by Mission")
        print("7. Assign Shift")
        print("8. Cancel Shift")
        print("9. Show Shift")
        print("10. Count Shifts for Employee")
        print("11. Display All Shifts in Progress")
        print("12. Count Shift Days in Month")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            eid = input("Employee ID: ")
            name = input("Name: ")
            salary = float(input("Salary: "))
            mission = input(f"Mission {missions}: ")
            add_employee(eid, name, salary, mission)
        elif choice == "2":
            eid = input("Employee ID to remove: ")
            remove_employee(eid)
        elif choice == "3":
            eid = input("Employee ID to show: ")
            show_employee(eid)
        elif choice == "4":
            display_employees()
        elif choice == "5":
            name = input("Name to search: ")
            e = search_employee_by_name(name)
            if e: print(e)
        elif choice == "6":
            mission = input(f"Mission {missions}: ")
            results = search_employee_by_mission(mission)
            for e in results:
                print(e)
        elif choice == "7":
            sid = input("Shift ID: ")
            eid = input("Employee ID: ")
            start_date = input("Start Date (YYYY-MM-DD): ")
            end_date = input("End Date (YYYY-MM-DD): ")
            location = input("Location: ")
            assign_shift(sid, eid, start_date, end_date, location)
        elif choice == "8":
            sid = input("Shift ID to cancel: ")
            cancel_shift(sid)
        elif choice == "9":
            sid = input("Shift ID to show: ")
            show_shift(sid)
        elif choice == "10":
            eid = input("Employee ID: ")
            count_shifts_for_employee(eid)
        elif choice == "11":
            display_all_shifts()
        elif choice == "12":
            month = int(input("Month (1-12): "))
            year = int(input("Year: "))
            count_shift_days(month, year)
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

# Run menu
if __name__ == "__main__":
    menu()
