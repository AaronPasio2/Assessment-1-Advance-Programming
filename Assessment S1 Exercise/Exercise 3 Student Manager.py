import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv, os

def grade(p):
    if p >= 70: return "A"
    elif p >= 60: return "B"
    elif p >= 50: return "C"
    elif p >= 40: return "D"
    return "F"

def ensure_file(file="studentMarks.txt"):
    """Create empty file if missing"""
    if not os.path.exists(file):
        with open(file, "w", newline="") as f:
            pass  

def load_data(file="studentMarks.txt"):
    ensure_file(file)
    data = []
    with open(file) as f:
        r = csv.reader(f)
        next(r, None)
        for row in r:
            if len(row) < 6: continue
            code, name = row[0], row[1]
            c1, c2, c3, exam = map(int, row[2:6])
            cw = c1 + c2 + c3
            total = ((cw + exam) / 160) * 100
            data.append({"code": code, "name": name, "cw": cw, "exam": exam,
                         "percent": total, "grade": grade(total)})
    return data

def save_data(file="studentMarks.txt"):
    with open(file, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow([len(students)])
        for s in students:
            avg_cw = s["cw"] // 3
            w.writerow([s["code"], s["name"], avg_cw, avg_cw, avg_cw, s["exam"]])

def show(s):
    t.insert(tk.END, f"Name: {s['name']}\nID: {s['code']}\n"
                     f"Coursework: {s['cw']}\nExam: {s['exam']}\n"
                     f"Overall: {s['percent']:.1f}%\nGrade: {s['grade']}\n\n")

def refresh_combo():
    combo["values"] = [f"{s['name']} ({s['code']})" for s in students]
    combo.set("")

def view_all():
    t.delete(1.0, tk.END)
    if not students: return t.insert(tk.END, "No student records.\n")
    total = 0
    for s in students:
        show(s)
        total += s["percent"]
    avg = total / len(students)
    t.insert(tk.END, f"Total Students: {len(students)}\nAverage: {avg:.2f}%")

def view_one():
    t.delete(1.0, tk.END)
    sel = combo.get()
    if not sel: return t.insert(tk.END, "Select a student.")
    for s in students:
        if f"{s['name']} ({s['code']})" == sel: show(s); return

def highest():
    if students:
        t.delete(1.0, tk.END)
        t.insert(tk.END, "Highest Scoring Student\n\n")
        show(max(students, key=lambda x: x["percent"]))

def lowest():
    if students:
        t.delete(1.0, tk.END)
        t.insert(tk.END, "Lowest Scoring Student\n\n")
        show(min(students, key=lambda x: x["percent"]))

def sort_records():
    if not students: return messagebox.showinfo("Info", "No records.")
    asc = messagebox.askyesno("Sort", "Sort ascending?")
    students.sort(key=lambda x: x["percent"], reverse=not asc)
    save_data(); refresh_combo(); view_all()

def add_record():
    code = simpledialog.askstring("Add", "Student code:")
    name = simpledialog.askstring("Add", "Student name:")
    try:
        c1, c2, c3 = [int(simpledialog.askstring("Add", f"Coursework {i+1} (0-20):")) for i in range(3)]
        exam = int(simpledialog.askstring("Add", "Exam mark (0-100):"))
    except: return messagebox.showerror("Error", "Invalid input.")
    cw = c1 + c2 + c3
    p = ((cw + exam) / 160) * 100
    students.append({"code": code, "name": name, "cw": cw, "exam": exam, "percent": p, "grade": grade(p)})
    save_data(); refresh_combo()
    messagebox.showinfo("Success", "Student added!")

def delete_record():
    sel = combo.get()
    if not sel: return messagebox.showinfo("Info", "Select a student.")
    for s in students:
        if f"{s['name']} ({s['code']})" == sel:
            students.remove(s); save_data(); refresh_combo()
            t.delete(1.0, tk.END)
            t.insert(tk.END, f"Deleted: {s['name']}\n"); return

def update_record():
    sel = combo.get()
    if not sel: return messagebox.showinfo("Info", "Select a student.")
    for s in students:
        if f"{s['name']} ({s['code']})" == sel:
            try:
                new_exam = int(simpledialog.askstring("Update", "New exam mark (0–100):"))
            except: return messagebox.showerror("Error", "Invalid input.")
            s["exam"] = new_exam
            s["percent"] = ((s["cw"] + new_exam) / 160) * 100
            s["grade"] = grade(s["percent"])
            save_data(); refresh_combo()
            messagebox.showinfo("Done", "Record updated.")
            return

root = tk.Tk()
root.title("Student Manager")
root.geometry("680x550")
root.config(bg="white")
root.resizable(False, False) 

students = load_data()

tk.Label(root, text="Student Manager", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

f1 = tk.Frame(root, bg="white"); f1.pack(pady=5)
for txt, cmd in [("View All", view_all), ("Highest", highest), ("Lowest", lowest)]:
    tk.Button(f1, text=txt, width=15, command=cmd).pack(side="left", padx=5)

f2 = tk.Frame(root, bg="white"); f2.pack(pady=5)
for txt, cmd in [("Sort", sort_records), ("Add", add_record),
                 ("Delete", delete_record), ("Update", update_record)]:
    tk.Button(f2, text=txt, width=15, command=cmd).pack(side="left", padx=5)

f3 = tk.Frame(root, bg="white"); f3.pack(pady=10)
tk.Label(f3, text="Select Student:", bg="white").pack(side="left")
combo = ttk.Combobox(f3, values=[f"{s['name']} ({s['code']})" for s in students], width=25)
combo.pack(side="left", padx=5)
tk.Button(f3, text="View Individual", command=view_one).pack(side="left")

t = tk.Text(root, width=75, height=18, relief="solid", borderwidth=1)
t.pack(pady=10)

root.mainloop()
