import tkinter as tk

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
root.mainloop()