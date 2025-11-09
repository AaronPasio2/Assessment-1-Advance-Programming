import tkinter as tk

window = tk.Tk()
window.title("Text Capitalizer")
window.geometry("450x400")
window.resizable(False, False)

def convert_text():
    input_text = entry_text.get()
    uppercase_text = input_text.upper()
    result_label.config(text=uppercase_text)

def clear_fields():
    entry_text.delete(0, tk.END)
    result_label.config(text="")

tk.Label(window, text="Capitalize Your Text", font=("Arial", 20, "bold")).pack(pady=20)
tk.Label(window, text="Enter text to convert to UPPERCASE:", font=("Arial", 12)).pack(pady=10)

entry_text = tk.Entry(window, font=("Arial", 14), width=30)
entry_text.pack(pady=10)

button_frame = tk.Frame(window)
button_frame.pack(pady=15)

tk.Button(button_frame, text="UPPERCASE", command=convert_text,
          font=("Arial", 11, "bold"), width=18).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Clear", command=clear_fields,
          font=("Arial", 11, "bold"), width=10).grid(row=0, column=1, padx=5)

tk.Label(window, text="Result:", font=("Arial", 12, "bold")).pack(pady=10)
result_label = tk.Label(window, text="", font=("Arial", 14, "bold"), wraplength=380)
result_label.pack(pady=10)

window.mainloop()
