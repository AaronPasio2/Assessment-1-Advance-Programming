import tkinter as tk

root = tk.Tk()
root.title("☕ Welcome to Coffee Machine")
root.geometry("420x560")
root.config(bg="#6F4E37")
root.resizable(False, False)

def make_coffee():
    top = tk.Toplevel(root)
    top.title("☕ Your Coffee is Ready!")
    top.config(bg="#6F4E37")
    top.geometry("300x350")
    top.resizable(False, False)

    tk.Label(top, text="☕  Coffee Time!", font=("Verdana", 18, "bold"),
             bg="#6F4E37", fg="white").pack(pady=10)

    tk.Label(top, text="☕", font=("Arial", 80), bg="#6F4E37", fg="white").pack(pady=20)

    tk.Button(top, text="Enjoy!", command=top.destroy,
              bg="#8B5E3C", fg="white", width=10).pack(pady=20)

tk.Label(root, text="Choose Your Coffee", font=("Arial", 16),
         bg="#6F4E37", fg="white").pack(pady=5)

coffee_type = tk.StringVar(value="Cappuccino")
tk.Label(root, text="Coffee Type:", font=("Arial", 12),
         bg="#6F4E37", fg="white").pack()
types = ["Espresso", "Cappuccino", "Latte", "Mocha", "Americano"]
for t in types:
    tk.Radiobutton(root, text=t, variable=coffee_type, value=t,
                   bg="#6F4E37", fg="white", selectcolor="#8B5E3C").pack(anchor="w", padx=80)

tk.Label(root, text="Sugar Level:", font=("Arial", 12),
         bg="#6F4E37", fg="white").pack()
sugar = tk.StringVar(value="Normal")
tk.OptionMenu(root, sugar, "No Sugar", "Less", "Normal", "High").pack(pady=5)

tk.Label(root, text="Milk Type:", font=("Arial", 12),
         bg="#6F4E37", fg="white").pack()
milk = tk.StringVar(value="Regular Milk")
tk.OptionMenu(root, milk, "Regular Milk", "Soy Milk", "Whole Milk", "Oat Milk").pack(pady=5)

tk.Label(root, text="Add-ons:", font=("Arial", 12),
         bg="#6F4E37", fg="white").pack()
cream = tk.BooleanVar(value=False)
choco = tk.BooleanVar(value=False)
tk.Checkbutton(root, text="Whipped Cream", variable=cream,
               bg="#6F4E37", fg="white", selectcolor="#8B5E3C").pack()
tk.Checkbutton(root, text="Chocolate Topping", variable=choco,
               bg="#6F4E37", fg="white", selectcolor="#8B5E3C").pack()

tk.Button(root, text="Brew My Coffee", command=make_coffee,
          bg="#8B5E3C", fg="white").pack(pady=20)

root.mainloop()