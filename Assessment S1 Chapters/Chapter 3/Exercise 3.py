import tkinter as tk
from tkinter import ttk
import math

class AreaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Area Calculator")
        self.geometry("400x250")
        self.resizable(False, False)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True)

        self.circle_tab = self.circle_tab()
        self.square_tab = self.square_tab()
        self.rectangle_tab = self.rectangle_tab()

    def circle_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='Circle')

        tk.Label(tab, text="Radius:").pack()
        self.radius_entry = tk.Entry(tab)
        self.radius_entry.pack()
        self.circle_result = tk.Label(tab, text="")
        self.circle_result.pack(pady=10)
        tk.Button(tab, text="Calculate", command=self.calc_circle).pack()

        return tab

    def square_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='Square')

        tk.Label(tab, text="Side Length:").pack()
        self.side_entry = tk.Entry(tab)
        self.side_entry.pack()
        self.square_result = tk.Label(tab, text="")
        self.square_result.pack(pady=10)
        tk.Button(tab, text="Calculate", command=self.calc_square).pack()

        return tab

    def rectangle_tab(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text='Rectangle')

        tk.Label(tab, text="Width:").pack()
        self.width_entry = tk.Entry(tab)
        self.width_entry.pack()
        tk.Label(tab, text="Height:").pack()
        self.height_entry = tk.Entry(tab)
        self.height_entry.pack()
        self.rect_result = tk.Label(tab, text="")
        self.rect_result.pack(pady=10)
        tk.Button(tab, text="Calculate", command=self.calc_rect).pack()

        return tab

    def calc_circle(self):
        try:
            r = float(self.radius_entry.get())
            area = math.pi * r * r
            self.circle_result.config(text=f"Area: {area:.2f}")
        except ValueError:
            self.circle_result.config(text="Invalid input!")

    def calc_square(self):
        try:
            s = float(self.side_entry.get())
            area = s * s
            self.square_result.config(text=f"Area: {area:.2f}")
        except ValueError:
            self.square_result.config(text="Invalid input!")

    def calc_rect(self):
        try:
            w = float(self.width_entry.get())
            h = float(self.height_entry.get())
            area = w * h
            self.rect_result.config(text=f"Area: {area:.2f}")
        except ValueError:
            self.rect_result.config(text="Invalid input!")

if __name__ == "__main__":
    AreaApp().mainloop()