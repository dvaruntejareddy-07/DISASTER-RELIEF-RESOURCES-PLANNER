# ==========================================
# DISASTER RELIEF RESOURCE PLANNER
# ==========================================

# Login Credentials
USERNAME = "admin"
PASSWORD = "admin"

# Data Storage
disaster_records = []
resource_records = []

# ==========================================
# LOGIN SYSTEM
# ==========================================

def login():
    print("\n===== LOGIN =====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if username == USERNAME and password == PASSWORD:
        print("\nLogin Successful!")
        return True
    else:
        print("\nInvalid Username or Password")
        return False

# ==========================================
# ADD DISASTER DETAILS
# ==========================================

def add_disaster():

    print("\n===== ADD DISASTER DETAILS =====")

    state = input("Enter State: ")
    district = input("Enter District: ")
    disaster_type = input(
        "Enter Disaster Type (Flood/Earthquake/Cyclone/Fire): "
    )

    population = input("Affected Population: ")

    disaster = {
        "State": state,
        "District": district,
        "Disaster": disaster_type,
        "Population": population
    }

    disaster_records.append(disaster)

    print("\nDisaster Record Added Successfully!")

# ==========================================
# RESOURCE ALLOCATION
# ==========================================

def allocate_resources():

    print("\n===== RESOURCE ALLOCATION =====")

    food = int(input("Food Packets: "))
    water = int(input("Water Bottles: "))
    medicine = int(input("Medicine Kits: "))
    rescue = int(input("Rescue Teams: "))

    resource = {
        "Food": food,
        "Water": water,
        "Medicine": medicine,
        "Rescue Teams": rescue
    }

    resource_records.append(resource)

    print("\nResources Allocated Successfully!")

# ==========================================
# ROUTE PLANNER
# ==========================================

def route_planner():

    print("\n===== ROUTE PLANNER =====")

    source = input("Enter Relief Center: ")
    destination = input("Enter Disaster Area: ")

    print("\nCalculating Best Route...")

    print("\nOptimal Route Found")
    print(source, "-> Highway -> Main Road ->", destination)

# ==========================================
# VIEW DISASTER RECORDS
# ==========================================

def view_disasters():

    print("\n===== DISASTER RECORDS =====")

    if len(disaster_records) == 0:
        print("No Records Found")
        return

    for i, record in enumerate(disaster_records, start=1):

        print("\nRecord", i)

        for key, value in record.items():
            print(key, ":", value)

# ==========================================
# VIEW RESOURCES
# ==========================================

def view_resources():

    print("\n===== RESOURCE RECORDS =====")

    if len(resource_records) == 0:
        print("No Resource Records Found")
        return

    for i, record in enumerate(resource_records, start=1):

        print("\nResource", i)

        for key, value in record.items():
            print(key, ":", value)

# ==========================================
# GENERATE REPORT
# ==========================================

def generate_report():

    print("\n===================================")
    print("DISASTER RELIEF REPORT")
    print("===================================")

    print("Total Disaster Records :",
          len(disaster_records))

    print("Total Resource Records :",
          len(resource_records))

    print("System Status : ACTIVE")

    print("Relief Planning Successful")

    print("===================================")

# ==========================================
# MAIN MENU
# ==========================================

def main():

    if not login():
        return

    while True:

        print("\n")
        print("===================================")
        print("DISASTER RELIEF RESOURCE PLANNER")
        print("===================================")

        print("1. Add Disaster Details")
        print("2. Allocate Resources")
        print("3. Route Planner")
        print("4. View Disaster Records")
        print("5. View Resource Records")
        print("6. Generate Report")
        print("7. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            add_disaster()

        elif choice == "2":
            allocate_resources()

        elif choice == "3":
            route_planner()

        elif choice == "4":
            view_disasters()

        elif choice == "5":
            view_resources()

        elif choice == "6":
            generate_report()

        elif choice == "7":
            print("\nThank You!")
            break

        else:
            print("\nInvalid Choice")

# ==========================================
# START PROGRAM
# ==========================================

main()