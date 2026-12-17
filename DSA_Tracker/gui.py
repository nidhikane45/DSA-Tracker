import tkinter as tk
from tkinter import ttk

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

total_label = tk.Label(stats, text="Total Problems = 0", font=('Arial', 10), bg="#dbeafe")
total_label.grid(row=0, column=0, padx=30)

easy_label = tk.Label(stats, text="Easy = 0", font=('Arial', 10), bg="#dbeafe")
easy_label.grid(row=0, column=1, padx=30)

medium_label = tk.Label(stats, text="Medium = 0", font=('Arial', 10), bg="#dbeafe")
medium_label.grid(row=0, column=2, padx=30)

hard_label = tk.Label(stats, text="Hard = 0", font=('Arial', 10), bg="#dbeafe")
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
difficulty_combo = ttk.Combobox(
    input_frame, 
    values = ["Yes", "No"],
    state="readonly",
    width=22
)
difficulty_combo.grid(row=3, column=3, padx=10, pady=5)

add_button = tk.Button(
    input_frame,
    text="Add Problem",
    font=("Arial", 13, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    pady=5
)
add_button.grid(row=4, column=0, columnspan=4, pady=15)

columns = (
    "ID",
    "Problem",
    "Platform",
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

root.mainloop()