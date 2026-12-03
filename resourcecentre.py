# ============================================================
# Resource Centre System
# ============================================================
MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
l = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]

def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")

def menu():
    x = -1
    # valid choices are 0 to 4 (0 = Quit)
    while not 0 <= x <= 5:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        x = int(input("Enter your choice >"))
        if not 0 <= x <= 5:
            print("Invalid choice, please enter again.\n")
        elif x == 5:
            print("Cameras available:", count_available(c))
            print("Laptops available:", count_available(l))
    return x

def add_item():
    print_header("Add an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == 1:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        cameras.append([tag, desc, "Yes", ""])
        print("Digital camera added.")
    elif t == 2:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        l.append([tag, desc, "Yes", ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")
def display_items():
    print_header("Display available items")
    for i in cameras:
        if i[2] == "Yes":
            print(i[0], i[1])
    for i in l:
        if i[2] == "Yes":
            print(i[0], i[1])
def loan_item():
    print_header("Add an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == 1:
        for i in cameras:
            if i[2] == "Yes":
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        d = input("Enter due date >")
        for i in cameras:
            if i[0] == tag:
                if i[2] == "Yes":
                    i[2] = "No"
                    i[3] = d
                    print("Camera", tag, "loaned out.")
    elif t == 2:
        for i in l:
            if i[2] == "Yes":
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        d = input("Enter due date >")
        for i in l:
            if i[0] == tag:
                if i[2] == "Yes":
                    i[2] = "No"
                    i[3] = d
                    print("Laptop", tag, "loaned out.")
    else:
        print("Invalid item type.")
def return_item():
    print_header("Return an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    t = int(input("Enter option to select item type >"))
    if t == 1:
        tag = input("Enter asset tag >")
        for i in cameras:
            if i[0] == tag:
                i[2] = "Yes"
                i[3] = ""
                print("Camera", tag, "returned.")
    elif t == 2:
        tag = input("Enter asset tag >")
        for i in l:
            if i[0] == tag:
                i[2] = "Yes"
                i[3] = ""
                print("Laptop", tag, "returned.")
    else:
        print("Invalid item type.")
def display_counts():
    camera_count = sum(1 for i in cameras if i[2] == "Yes")
    laptop_count = sum(1 for i in l if i[2] == "Yes")
    print(f"Available Digital Cameras: {camera_count}")
    print(f"Available Laptops: {laptop_count}")
def go():
    choice = menu()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
            choice = menu()
    print("Good bye.")