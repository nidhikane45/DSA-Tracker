from datetime import date
import json

try:
    with open("problems.json", "r") as file:
        problems = json.load(file)

except FileNotFoundError:
    problems = []

def save_problems():
    with open("problems.json", "w") as file:
        json.dump(problems, file, indent=4)

def add_problems():
    name = input("Enter problem name (or done) - ")
    platform = input("Enter platform name - ")
    difficulty = input("Enter difficulty - ")
    approach = input("Enter approach used - ")
    tookHelp = input("Solved by yourself? (Yes/No) - ")
    solved_date = input("Enter date solved (DD-MM-YYYY) - ")
    revision_date = input("Enter date revised (DD-MM-YYYY) - ")
    
    problem = {
        "name" : name,
        "platform" : platform,
        "difficulty" : difficulty,
        "approach" : approach,
        "tookHelp" : tookHelp,
        "solved_date" : solved_date,
        "revision_date" : revision_date
    }
    
    problems.append(problem)
    save_problems()

def display_problems():
    if len(problems) == 0:
        print("No problems found!")
        return

    for i, problem in enumerate(problems, start=1):
        print(f"\nProblem {i}")
        print("Name - ", problem["name"])
        print("Platform - ", problem["platform"])
        print("Difficulty - ", problem["difficulty"])
        print("Approach - ", problem["approach"])
        print("Help - ", problem["tookHelp"])
        print("Solved Date - ", problem["solved_date"])
        print("Revision Date - ", problem["revision_date"])

def search_problem():
    search_name = input("Enter problem name to search - ")

    for problem in problems:
        if problem["name"].lower() == search_name.lower():
            return problem

    return None

def update_problem():
    problem = search_problem()

    if problem is None:
        print("Problem not found!")
        return

    choice = input("Update approach (yes/no) - ")
    if choice.lower() == "yes":
        problem["approach"] = input("Enter new approach - ")

    choice = input("Update difficulty (yes/no) - ")
    if choice.lower() == "yes":
        problem["difficulty"] = input("Enter difficulty - ")

    problem["revision_date"] = str(date.today())
    save_problems()

def delete_problem():
    problem = search_problem()
    
    if problem is None:
        print("Problem not found!")
        return

    problems.remove(problem)
    save_problems()

while True:
    print("1. Add problem")
    print("2. Display problem")
    print("3. Save problem")
    print("4. Delete problem")
    print("5. Update problem")
    print("6. Exit")
    choice = int(input("Enter your preferred choice - "))

    if(choice == 1):
        add_problems()
    elif(choice == 2):
        display_problems()
    elif(choice == 3):
        save_problems()
    elif(choice == 4):
        delete_problem()
    elif(choice == 5):
        update_problem()
    elif(choice == 6):
        print("Exiting...")
        break
    else:
        print("Invalid choice!")