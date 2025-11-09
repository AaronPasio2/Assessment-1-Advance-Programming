import tkinter as tk
from datetime import date

window = tk.Tk()
window.title("Age Calculator")
window.geometry("400x300")
window.resizable(False, False)

def calculate_age():
    try:
        birth_date = entry_dob.get()
        month, day, year = map(int, birth_date.split('/'))
        today = date.today()
        age = today.year - year
        if (today.month, today.day) < (month, day):
            age -= 1
        result_label.config(text=f"Your age is {age} years")
    except:
        result_label.config(text="Invalid format! Use MM/DD/YYYY")

tk.Label(window, text="Calculate Your Age", font=("Arial", 18, "bold")).pack(pady=20)
tk.Label(window, text="Enter your date of birth (MM/DD/YYYY):", font=("Arial", 12)).pack(pady=10)

entry_dob = tk.Entry(window, font=("Arial", 14), width=20, justify="center")
entry_dob.pack(pady=5)

tk.Button(window, text="Calculate Age", command=calculate_age,
          font=("Arial", 12), width=15).pack(pady=15)

result_label = tk.Label(window, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=20)

window.mainloop()
