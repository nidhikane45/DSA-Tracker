import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from database import save_problem, get_all_problems, search_problem_gui, delete_problem_gui

def fill_table(records):
    for row in problem_table.get_children():
        problem_table.delete(row)

    for record in records:
        problem_table.insert("", tk.END, values=record)

def update_stats(records):
    total = len(records)
    total_label.config(text=f"Total Problems = {total}")
    
    easyCount = 0
    medCount = 0    
    hardCount = 0
    
    for i in records:
        if i[4] == "Easy":
            easyCount += 1
        elif i[4] == "Medium":
            medCount += 1
        else:
            hardCount += 1
    
    easy_label.config(text=f"Easy = {easyCount}")
    medium_label.config(text=f"Medium = {medCount}")
    hard_label.config(text=f"Hard = {hardCount}")

def load_problems():
    fill_table(get_all_problems())

    records = get_all_problems()
    update_stats(records)

def add_problem_gui():
    name = name_entry.get()
    platform = platform_entry.get()
    approach = approach_entry.get()
    difficulty = difficulty_combo.get()
    date_solved = dateSolved_entry.get()
    took_help = tookHelp_combo.get()

    if not name or not platform or not approach or not difficulty or not date_solved or not took_help:
        messagebox.showwarning("Missing Details", "Please fill all fields!")
        return
    
    save_problem(name, platform, approach, difficulty, date_solved, took_help)

    load_problems()

    name_entry.delete(0, tk.END)
    platform_entry.delete(0, tk.END)
    approach_entry.delete(0, tk.END)
    difficulty_combo.set("")
    dateSolved_entry.delete(0, tk.END)
    tookHelp_combo.set("")

def search_gui():
    search_item = search_entry.get()
    if not search_item:
        messagebox.showwarning("Missing Details", "Please enter a problem name to search!")
        return
    
    record = search_problem_gui(search_item)

    if record == []:
        messagebox.showinfo("No Results", "No problems found with that name.")
        return
    
    fill_table(record)

root = tk.Tk()

root.title("DSA Tracker")
root.configure(bg="#f4f4f4")
root.geometry("900x600")

header_frame = tk.Frame(root, bg="#dbeafe", height=100)
header_frame.pack(fill='x', padx=20, pady=20)

dashboard_frame = tk.Frame(root, bg="#dbeafe", height=100)
dashboard_frame.pack(fill='x', padx=20, pady=10)

input_frame = tk.Frame(root, bg="#dbeafe", height=100)
input_frame.pack(fill='x', padx=20, pady=10)

records_frame = tk.Frame(root, bg="#dbeafe", height=100)
records_frame.pack(fill='both', expand="True", padx=20, pady=20)

title = tk.Label(
    header_frame, 
    text="DSA Tracker", font=('Arial', 22, "bold"),
    bg="#dbeafe"
)
title.pack(pady=(15, 5)) 

sub_title = tk.Label(
    header_frame, 
        text="Track your DSA Progress", font=('Arial', 15),
        bg="#dbeafe"
)
sub_title.pack()

dashboard_title = tk.Label(
    dashboard_frame,
    text="Your Progress", font=("Arial", 22, "bold"),
    bg="#e0f2fe"
)
dashboard_title.pack(pady=5)

stats = tk.Frame(dashboard_frame, bg="#e0f2fe")
stats.pack(pady=5)

total_label = tk.Label(stats, font=('Arial', 10), bg="#dbeafe")
total_label.grid(row=0, column=0, padx=30)

easy_label = tk.Label(stats, font=('Arial', 10), bg="#dbeafe")
easy_label.grid(row=0, column=1, padx=30)

medium_label = tk.Label(stats, font=('Arial', 10), bg="#dbeafe")
medium_label.grid(row=0, column=2, padx=30)

hard_label = tk.Label(stats, font=('Arial', 10), bg="#dbeafe")
hard_label.grid(row=0, column=3, padx=30)

input_label = tk.Label(
    input_frame,
    text="Add new problem",
    font=('Arial', 14, "bold"), bg="#fef3c7"
)
input_label.grid(row=0, column=0, columnspan=4, pady=10)

tk.Label(input_frame, text="Problem Name: ").grid(row=1, column=0, padx=10, pady=5)
name_entry = ttk.Entry(input_frame, width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Platform Name: ").grid(row=1, column=2, padx=10, pady=5)
platform_entry = ttk.Entry(input_frame, width=25)
platform_entry.grid(row=1, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Approach: ").grid(row=2, column=0, padx=10, pady=5)
approach_entry = ttk.Entry(input_frame, width=25)
approach_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Difficulty: ").grid(row=2, column=2, padx=10, pady=5)
difficulty_combo = ttk.Combobox(
    input_frame, 
    values = ["Easy", "Medium", "Hard"],
    state="readonly",
    width=22
)
difficulty_combo.grid(row=2, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Date Solved: ").grid(row=3, column=0, padx=10, pady=5)
dateSolved_entry = ttk.Entry(input_frame, width=25)
dateSolved_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Solved by yourself?: ").grid(row=3, column=2, padx=10, pady=5)
tookHelp_combo = ttk.Combobox(
    input_frame, 
    values = ["Yes", "No"],
    state="readonly",
    width=22
)
tookHelp_combo.grid(row=3, column=3, padx=10, pady=5)

add_button = tk.Button(
    input_frame,
    text="Add Problem",
    font=("Arial", 13, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    pady=5,
    command=add_problem_gui
)
add_button.grid(row=4, column=0, columnspan=4, pady=15)

columns = (
    "ID",
    "Problem",
    "Platform",
    "Approach",
    "Difficulty",
    "Date Solved",
    "Revision Date",
    "Took Help"
)

problem_table = ttk.Treeview (
    records_frame,
    columns=columns,
    show="headings"
)

for col in columns:
    problem_table.heading(col, text=col)
    problem_table.column(col, width=110, anchor="center")

problem_table.pack(side="left", fill="both", expand=True, padx=10, pady=10)

scrollbar = ttk.Scrollbar (
    records_frame, 
    orient="vertical",
    command=problem_table.yview
)
problem_table.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y", pady=10)

tk.Label(input_frame, text="Search Problem: ").grid(row=5, column=0, padx=10, pady=5)
search_entry = ttk.Entry(input_frame, width=25)
search_entry.grid(row=5, column=1, padx=10, pady=5)

search_button = tk.Button(
    input_frame,
    text="Search",
    font=("Arial", 13, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    pady=5,
    command=search_gui
)
search_button.grid(row=5, column=2, padx=10, pady=5)

def show_all():
    search_entry.delete(0, tk.END)
    load_problems()

show_all_button = tk.Button(
    input_frame,
    text="Show All",    
    font=("Arial", 13, "bold"),
    bg="#2563eb",   
    fg="white",
    padx=15,
    pady=5,
    command=show_all
)
show_all_button.grid(row=5, column=3, padx=10, pady=5)

def delete_selected():
    selected = problem_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a problem first!")
        return

    data = problem_table.item(selected[0])
    problem_id = data["values"][0]

    if messagebox.askyesno("Confirm", "Delete this problem?"):
        delete_problem_gui(problem_id)
        load_problems()

menu = tk.Menu(root, tearoff=0)
menu.add_command(label="Delete", command=delete_selected)

def show_menu(event):
    row = problem_table.identify_row(event.y)
    if row:
        problem_table.selection_set(row)
        menu.tk_popup(event.x_root, event.y_root)

problem_table.bind("<Button-3>", show_menu)
load_problems()

root.mainloop()