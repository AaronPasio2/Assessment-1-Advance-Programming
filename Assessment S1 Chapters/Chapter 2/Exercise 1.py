import tkinter as tk

window = tk.Tk()
window.title("Welcome")
window.geometry("400x200")
window.resizable(False, False)
window.config(bg="#FFB700")  
label = tk.Label(window, text="Welcome to Tkinter",
 font=("Arial", 16, "bold"),
 bg="#FFB700")
label.pack(pady=60)

window.mainloop()
