import tkinter as tk

window = tk.Tk()
window.title("Temperature Converter")
window.geometry("400x300")
window.config(bg="#FFFFFF")  
window.resizable(False, False)

def celsius_to_fahrenheit():
    try:
        celsius = float(entry_temp.get())
        fahrenheit = (celsius * 9/5) + 32
        result_label.config(text=f"{celsius}°C = {fahrenheit:.2f}°F")
    except:
        result_label.config(text="Please enter a valid number!")

def fahrenheit_to_celsius():
    try:
        fahrenheit = float(entry_temp.get())
        celsius = (fahrenheit - 32) * 5/9
        result_label.config(text=f"{fahrenheit}°F = {celsius:.2f}°C")
    except:
        result_label.config(text="Please enter a valid number!")

tk.Label(window, text="🌡️ Temperature Converter", font=("Arial", 18, "bold"),
         bg="#FFFFFF", fg="#2C3E50").pack(pady=20)

tk.Label(window, text="Enter Temperature:", font=("Arial", 12),
         bg="#FFFFFF", fg="#34495E").pack(pady=10)
entry_temp = tk.Entry(window, font=("Arial", 14), width=20, justify="center")
entry_temp.pack(pady=5)

button_frame = tk.Frame(window, bg="#FFFFFF")
button_frame.pack(pady=20)

tk.Button(button_frame, text="Celsius → Fahrenheit", command=celsius_to_fahrenheit,
          bg="#3498DB", fg="white", font=("Arial", 10), width=18).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Fahrenheit → Celsius", command=fahrenheit_to_celsius,
          bg="#E74C3C", fg="white", font=("Arial", 10), width=18).grid(row=0, column=1, padx=5)

result_label = tk.Label(window, text="Result will appear here", font=("Arial", 14, "bold"),
                        bg="#FFFFFF", fg="#16A085")
result_label.pack(pady=20)

window.mainloop()
