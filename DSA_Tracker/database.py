import sqlite3
from datetime import date

conn = sqlite3.connect("problems.db")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS problems (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        problem_name TEXT,
        platform TEXT,
        approach TEXT,
        difficulty TEXT,
        date_solved TEXT,
        revision_date TEXT,
        took_help TEXT)
""")

conn.commit()

def add_problems():
    name = input("Enter problem name - ")
    platform = input("Enter platform name - ")
    approach = input("Enter approach used - ")
    difficulty = input("Enter difficulty level - ")
    date_solved = input("Enter date solved - ")
    revision_date = input("Enter revision date - ")
    took_help = input("Solved by yourself? (Yes/No) - ")

    cursor.execute("""
        INSERT INTO problems (
        problem_name, platform, approach, difficulty, date_solved, revision_date, took_help)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, platform, approach, difficulty, date_solved, revision_date, took_help))

    conn.commit()

    print("Problem added successfully!")

def display_problems():
    cursor.execute("SELECT * FROM problems")
    
    records = cursor.fetchall()
    for i in records:
        print(i)

def search_problem():
    search_name = input("Enter problem to search - ")
    
    cursor.execute("SELECT * FROM problems WHERE problem_name = ?", (search_name, ))
    
    res = cursor.fetchone()
    print(res)

def update_problem():
    problem_id = int(input("Enter problem id - "))
    
    print("1. Approach")
    print("2. Difficulty Level")
    print("3. Solved by yourself? (Yes/No)")

    choice = int(input("What do you want to update? - "))

    if (choice == 1):
        value = input("Enter new approach - ")
        cursor.execute(
            "UPDATE problems SET approach = ? WHERE ID = ?", (value, problem_id)
        )
    elif (choice == 2):
        value = input("Enter new difficulty level - ")
        cursor.execute(
            "UPDATE problems SET difficulty = ? WHERE ID = ?", (value, problem_id)
        )
    elif (choice == 3):
            value = input("Solved by yourself? (Yes/No) - ")
            cursor.execute(
                "UPDATE problems SET took_help = ? WHERE ID = ?", (value, problem_id)
            )
    else:
        print("Invalid choice!")

    cursor.execute(
        "UPDATE problems SET revision_date = ? WHERE ID = ?", (date.today().strftime("%d-%m-%Y"), problem_id)
    )

    conn.commit()
    print("Updated successfully!")

def delete_problem():
    problem_id = int(input("Enter problem id - "))
    
    cursor.execute(
        "DELETE FROM problems WHERE ID = ?", (problem_id, )
    )
    conn.commit()