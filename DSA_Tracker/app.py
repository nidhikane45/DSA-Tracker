from database import add_problem, display_problems, search_problem, update_problem, delete_problem

while True:
    print("\nDSA Tracker")
    print("1. Add problem")
    print("2. Display problem")
    print("3. Search problem")
    print("4. Delete problem")
    print("5. Update problem")
    print("6. Exit")
    choice = int(input("Enter your preferred choice - "))

    if(choice == 1):
        add_problem()
    elif(choice == 2):
        display_problems()
    elif(choice == 3):
        search_problem()
    elif(choice == 4):
        delete_problem()
    elif(choice == 5):
        update_problem()
    elif(choice == 6):
        print("Exiting...")
        break
    else:
        print("Invalid choice!")