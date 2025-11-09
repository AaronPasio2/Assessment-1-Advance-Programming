import tkinter as tk

class ShapeDrawer(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Draw Shape")
        self.geometry("500x400")

        self.shape_var = tk.StringVar(value="Oval")
        shapes = ["Oval", "Rectangle", "Square", "Triangle"]
        tk.Label(self, text="Select shape:").pack()
        self.shape_menu = tk.OptionMenu(self, self.shape_var, *shapes)
        self.shape_menu.pack()

        tk.Button(self, text="Draw", command=self.draw_shape).pack(pady=10)
        self.canvas = tk.Canvas(self, width=350, height=300, bg="white")
        self.canvas.pack()

    def draw_shape(self):
        self.canvas.delete("all")
        shape = self.shape_var.get()
        if shape == "Oval":
            self.canvas.create_oval(50, 50, 250, 150, fill="lightblue")
        elif shape == "Rectangle":
            self.canvas.create_rectangle(50, 50, 250, 150, fill="lightgreen")
        elif shape == "Square":
            self.canvas.create_rectangle(100, 100, 200, 200, fill="lightpink")
        elif shape == "Triangle":
            self.canvas.create_polygon(150, 50, 250, 200, 50, 200, fill="lightyellow")

if __name__ == "__main__":
    ShapeDrawer().mainloop()