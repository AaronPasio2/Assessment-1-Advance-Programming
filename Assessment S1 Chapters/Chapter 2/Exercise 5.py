from tkinter import *

def add():
    result.set(float(num1.get()) + float(num2.get()))

def subtract():
    result.set(float(num1.get()) - float(num2.get()))

def multiply():
    result.set(float(num1.get()) * float(num2.get()))

def divide():
    try:
        if float(num2.get()) != 0:
            result.set(float(num1.get()) / float(num2.get()))
        else:
            result.set("Error")
    except ValueError:
        result.set("Invalid")

def modulo():
    try:
        if float(num2.get()) != 0:
            result.set(float(num1.get()) % float(num2.get()))
        else:
            result.set("Error")
    except ValueError:
        result.set("Invalid")

root = Tk()
root.title("Simple Calculator")
root.geometry("350x350")
root.resizable(False, False)
root.configure(bg="#f0f0f0")  

num1 = StringVar()
num2 = StringVar()
result = StringVar()

Label(root, text="Simple Calculator", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
Label(root, text="Enter first number:", bg="#f0f0f0").pack(pady=5)
Entry(root, textvariable=num1, font=("Arial", 11), justify="center").pack(pady=5)

Label(root, text="Enter second number:", bg="#f0f0f0").pack(pady=5)
Entry(root, textvariable=num2, font=("Arial", 11), justify="center").pack(pady=5)

Label(root, text="Result:", bg="#f0f0f0").pack(pady=5)
Entry(root, textvariable=result, font=("Arial", 11), justify="center", state="readonly").pack(pady=5)

frame = Frame(root, bg="#f0f0f0")
frame.pack(pady=10)

Button(frame, text="+", width=5, font=("Arial", 11, "bold"), command=add).grid(row=0, column=0, padx=5, pady=5)
Button(frame, text="-", width=5, font=("Arial", 11, "bold"), command=subtract).grid(row=0, column=1, padx=5, pady=5)
Button(frame, text="*", width=5, font=("Arial", 11, "bold"), command=multiply).grid(row=0, column=2, padx=5, pady=5)
Button(frame, text="/", width=5, font=("Arial", 11, "bold"), command=divide).grid(row=1, column=0, padx=5, pady=5)
Button(frame, text="%", width=5, font=("Arial", 11, "bold"), command=modulo).grid(row=1, column=1, padx=5, pady=5)
Button(frame, text="Clear", width=5, font=("Arial", 11, "bold"), command=lambda: [num1.set(""), num2.set(""), result.set("")]).grid(row=1, column=2, padx=5, pady=5)

root.mainloop()
