import tkinter as tk
from tkinter import ttk

class GreetingApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Greeting App")
        self.geometry("400x250")
        self.configure(bg="#696FC7")
        self.resizable(False, False)

        colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

        input_frame = tk.Frame(self, bg="#696FC7")
        input_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        tk.Label(input_frame, text="Greeting App", fg="white", bg="#696FC7", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(input_frame, text="Enter your name:", fg="white", bg="#696FC7").pack()
        self.name_entry = tk.Entry(input_frame)
        self.name_entry.pack(pady=5)

        tk.Label(input_frame, text="Choose text color:", fg="white", bg="#696FC7").pack()
        self.color_var = tk.StringVar(value=colors[0])
        ttk.Combobox(input_frame, textvariable=self.color_var, values=colors, state="readonly").pack(pady=5)

        tk.Button(input_frame, text="Update Greeting", command=self.update_greeting, bg="#A7AAE1").pack(pady=10)

        self.display_frame = tk.Frame(self, bg="#A7AAE1")
        self.display_frame.pack(side="right", fill="both", expand=True)
        self.greeting_label = tk.Label(self.display_frame, text="", bg="#A7AAE1", font=("Arial", 14))
        self.greeting_label.pack(pady=20)

    def update_greeting(self):
        name = self.name_entry.get()
        color = self.color_var.get()
        self.greeting_label.config(text=f"Hello, {name}!" if name else "", fg=color)

if __name__ == "__main__":
    GreetingApp().mainloop()
