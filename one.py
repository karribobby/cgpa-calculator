import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import numpy as np

courses = []

# Accept both letter and number grades
grade_point_map = {
    'A+': 10,
    'A': 9,
    'B': 8,
    'C': 7,
    'D': 6,
    'E': 5,
    'F': 0,
    '10': 10,
    '9': 9,
    '8': 8,
    '7': 7,
    '6': 6,
    '5': 5,
    '0': 0
}

def add_course():
    name = course_entry.get().strip()
    grade = grade_combo.get().strip().upper()
    try:
        credit = float(credit_entry.get())

        if name == "":
            raise ValueError("Course name is required.")
        if grade not in grade_point_map:
            raise ValueError("Invalid grade selected.")
        if credit <= 0:
            raise ValueError("Credit must be positive.")

        gp = grade_point_map[grade]
        courses.append((name, gp, credit))
        course_list.insert(tk.END, f"{name} | Grade: {grade} | Credit: {credit}")

        course_entry.delete(0, tk.END)
        grade_combo.set('')
        credit_entry.delete(0, tk.END)

    except ValueError as e:
        messagebox.showerror("Input Error", str(e))

def calculate_gpa():
    if not courses:
        messagebox.showwarning("No Courses", "Please add at least one course.")
        return

    grade_points = np.array([c[1] for c in courses])
    credits = np.array([c[2] for c in courses])

    gpa = np.sum(grade_points * credits) / np.sum(credits)
    result_label.config(text=f"GPA: {gpa:.2f}")

def clear_all():
    courses.clear()
    course_list.delete(0, tk.END)
    result_label.config(text="GPA: ")

# --- GUI Setup ---
root = tk.Tk()
root.title("GPA Calculator")
root.geometry("420x520")
root.resizable(False, False)

tk.Label(root, text="Course Name").pack()
course_entry = tk.Entry(root)
course_entry.pack()

tk.Label(root, text="Grade (Choose letter or number)").pack()
grade_combo = ttk.Combobox(root, values=["A+", "A", "B", "C", "D", "E", "F", "10", "9", "8", "7", "6", "5", "0"], state="readonly")
grade_combo.pack()

tk.Label(root, text="Credits").pack()
credit_entry = tk.Entry(root)
credit_entry.pack()

tk.Button(root, text="Add Course", command=add_course, bg="lightblue").pack(pady=5)

course_list = tk.Listbox(root, width=50)
course_list.pack(pady=10)

tk.Button(root, text="Calculate GPA", command=calculate_gpa, bg="lightgreen").pack(pady=5)
tk.Button(root, text="Clear All", command=clear_all, bg="lightcoral").pack(pady=5)

result_label = tk.Label(root, text="GPA: ", font=("Arial", 14))
result_label.pack(pady=10)

root.mainloop()
