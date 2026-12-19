import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from database import save_problem, get_all_problems, search_problem_gui, delete_problem_gui, update_problem_gui, mark_revised
BG = "#f4f6fb"       # window background
CARD = "#ffffff"     # panels
ACCENT = "#2563eb"   # buttons
TEXT = "#1f2937"     # main text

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
root.configure(bg=BG)
root.geometry("900x600")

header_frame = tk.Frame(root, bg=CARD)
header_frame.pack(fill='x', padx=20, pady=(20, 10))

dashboard_frame = tk.Frame(root, bg=CARD)
dashboard_frame.pack(fill='x', padx=20, pady=10)

input_frame = tk.Frame(root, bg=CARD)
input_frame.pack(fill='x', padx=20, pady=10)

search_frame = tk.Frame(root, bg=CARD)
search_frame.pack(fill='x', padx=20, pady=(0, 10))

records_frame = tk.Frame(root, bg=CARD)
records_frame.pack(fill='both', expand="True", padx=20, pady=20)

title = tk.Label(
    header_frame, 
    text="DSA Tracker", font=('Arial', 22, "bold"),
    bg=CARD
)
title.pack(pady=(10, 0)) 

sub_title = tk.Label(
    header_frame, 
        text="Track your DSA Progress", font=('Arial', 11),
        bg=CARD
)
sub_title.pack(pady=(0, 10))

dashboard_title = tk.Label(
    dashboard_frame,
    text="Your Progress", font=("Arial", 14, "bold"),
    bg=CARD
)
dashboard_title.pack(pady=(8, 0))

stats = tk.Frame(dashboard_frame, bg=CARD)
stats.pack(pady=5)

total_label = tk.Label(stats, font=('Arial', 12), bg=CARD)
total_label.grid(row=0, column=0, padx=30)

easy_label = tk.Label(stats, font=('Arial', 12), bg=CARD)
easy_label.grid(row=0, column=1, padx=30)

medium_label = tk.Label(stats, font=('Arial', 12), bg=CARD)
medium_label.grid(row=0, column=2, padx=30)

hard_label = tk.Label(stats, font=('Arial', 12), bg=CARD)
hard_label.grid(row=0, column=3, padx=30)

input_label = tk.Label(
    input_frame,
    text="Add new problem",
    font=('Arial', 14, "bold"), bg=CARD
)
input_label.grid(row=0, column=0, columnspan=4, pady=10)
input_frame.grid_anchor("center")

tk.Label(input_frame, text="Problem Name: ", bg=CARD).grid(row=1, column=0, padx=10, pady=5)
name_entry = ttk.Entry(input_frame, width=25)
name_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Platform Name: ", bg=CARD).grid(row=1, column=2, padx=10, pady=5)
platform_entry = ttk.Entry(input_frame, width=25)
platform_entry.grid(row=1, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Approach: ", bg=CARD).grid(row=2, column=0, padx=10, pady=5)
approach_entry = ttk.Entry(input_frame, width=25)
approach_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Difficulty: ", bg=CARD).grid(row=2, column=2, padx=10, pady=5)
difficulty_combo = ttk.Combobox(
    input_frame, 
    values = ["Easy", "Medium", "Hard"],
    state="readonly",
    width=22
)
difficulty_combo.grid(row=2, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Date Solved: ", bg=CARD).grid(row=3, column=0, padx=10, pady=5)
dateSolved_entry = ttk.Entry(input_frame, width=25)
dateSolved_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Solved by yourself?: ", bg=CARD).grid(row=3, column=2, padx=10, pady=5)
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
    bg=ACCENT,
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

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    rowheight=28,
    font=("Arial", 10),
    background=CARD,
    fieldbackground=CARD,
    foreground=TEXT
)
style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    background=BG,
    foreground=TEXT
)
style.map("Treeview", background=[("selected", ACCENT)])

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

tk.Label(search_frame, text="Search Problem: ").pack(side="left", padx=10, pady=10)
search_entry = ttk.Entry(search_frame, width=25)
search_entry.pack(side="left", padx=10)

search_button = tk.Button(
    search_frame,
    text="Search",
    font=("Arial", 13, "bold"),
    bg=ACCENT,
    fg="white",
    padx=15,
    pady=5,
    command=search_gui
)
search_button.pack(side="left", padx=10)

def show_all():
    search_entry.delete(0, tk.END)
    load_problems()

show_all_button = tk.Button(
    search_frame,
    text="Show All",    
    font=("Arial", 13, "bold"),
    bg=ACCENT,   
    fg="white",
    padx=15,
    pady=5,
    command=show_all
)
show_all_button.pack(side="left", padx=10)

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

def show_menu(event):
    row = problem_table.identify_row(event.y)
    if row:
        problem_table.selection_set(row)
        menu.tk_popup(event.x_root, event.y_root)

problem_table.bind("<Button-3>", show_menu)

def edit_selected():
    selected = problem_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a problem first!")
        return

    data = problem_table.item(selected[0])
    problem_id = data["values"][0]

    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Problem")   

    tk.Label(edit_window, text="Problem Name: ").grid(row=0, column=0, padx=10, pady=5)
    name_entry_edit = ttk.Entry(edit_window, width=25)  
    name_entry_edit.insert(0, data["values"][1])
    name_entry_edit.grid(row=0, column=1, padx=10, pady=5)
    
    tk.Label(edit_window, text="Platform Name: ").grid(row=1, column=0, padx=10, pady=5)
    platform_entry_edit = ttk.Entry(edit_window, width=25)  
    platform_entry_edit.insert(0, data["values"][2])
    platform_entry_edit.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(edit_window, text="Approach: ").grid(row=2, column=0, padx=10, pady=5)
    approach_entry_edit = ttk.Entry(edit_window, width=25)  
    approach_entry_edit.insert(0, data["values"][3])
    approach_entry_edit.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(edit_window, text="Difficulty: ").grid(row=3, column=0, padx=10, pady=5)
    difficulty_combo_edit = ttk.Combobox(   
        edit_window, 
        values = ["Easy", "Medium", "Hard"],
        state="readonly",
        width=22
    )
    difficulty_combo_edit.set(data["values"][4])
    difficulty_combo_edit.grid(row=3, column=1, padx=10, pady=5)    

    tk.Label(edit_window, text="Date Solved: ").grid(row=4, column=0, padx=10, pady=5)
    dateSolved_entry_edit = ttk.Entry(edit_window, width=25)    
    dateSolved_entry_edit.insert(0, data["values"][5])
    dateSolved_entry_edit.grid(row=4, column=1, padx=10, pady=5)

    tk.Label(edit_window, text="Solved by yourself?: ").grid(row=5, column=0, padx=10, pady=5)
    tookHelp_combo_edit = ttk.Combobox( 
        edit_window, 
        values = ["Yes", "No"],
        state="readonly",
        width=22
    )
    tookHelp_combo_edit.set(data["values"][7])
    tookHelp_combo_edit.grid(row=5, column=1, padx=10, pady=5)

    def save_changes():
        name = name_entry_edit.get()
        platform = platform_entry_edit.get()
        approach = approach_entry_edit.get()
        difficulty = difficulty_combo_edit.get()
        date_solved = dateSolved_entry_edit.get()
        took_help = tookHelp_combo_edit.get()

        if not name or not platform or not approach or not difficulty or not date_solved or not took_help:
            messagebox.showwarning("Missing Details", "Please fill all fields!")
            return

        update_problem_gui(problem_id, name, platform, approach, difficulty, date_solved, took_help)
        load_problems()
        edit_window.destroy()   

    save_button = tk.Button(
        edit_window,
        text="Save Changes",
        font=("Arial", 13, "bold"),
        bg=ACCENT,
        fg="white",
        padx=15,
        pady=5,
        command=save_changes
    )
    save_button.grid(row=6, column=0, columnspan=2, pady=15)

def mark_as_revised():
    selected = problem_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a problem first!")
        return

    data = problem_table.item(selected[0])
    problem_id = data["values"][0]
    mark_revised(problem_id)
    load_problems()

menu = tk.Menu(root, tearoff=0)
menu.add_command(label="Edit", command=edit_selected)
menu.add_command(label="Delete", command=delete_selected)
menu.add_command(label="Mark as Revised", command=mark_as_revised)
load_problems()

root.mainloop()