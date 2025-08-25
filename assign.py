"""
CREATE A PROGRAM THAT ASKS A USER FOR HIS EMPLOYEE ID NUMBER IF THE NUMBER EXITS ASK HIM THE INFORMATION HE WANTS TO ACCESS .IF HIS LEVEL REACH THE INFORMATION ACCESS LEVEL, DISPLAY THE INFORMATION.
"""
employees = {"John": {"name": "Alice", "access": 3}, "Ben": {"name": "Bob", "access": 2}, "Tom": {"name": "Charlie", "access": 1}}
info = {"Salary Data": 3, "Work Schedule": 1, "Project Details": 2, "Confidential Report": 4}

emp_id = input("Enter your employee ID: ")
if emp_id in employees:
    emp = employees[emp_id]
    print(f"Welcome, {emp['name']}!")
    print("Available info:")
    for k in info: print(f"- {k} (Level {info[k]})")
    req = input("What info do you want to access? ")
    if req in info:
        if emp["access"] >= info[req]:
            print(f"Access granted to '{req}'. Showing data...")
        else:
            print(f"Access denied. Your level is {emp['access']}, required is {info[req]}.")
    else:
        print("Requested info not found.")
else:
    print("Employee ID not recognized.")

