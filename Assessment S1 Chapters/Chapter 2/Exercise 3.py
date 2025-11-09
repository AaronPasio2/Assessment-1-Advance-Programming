from tkinter import *

root = Tk()
root.title("Login Page")
root.geometry("300x150")
root.resizable(False, False)

Label(root, text="Username:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky=E)
username_entry = Entry(root, width=25)
username_entry.grid(row=0, column=1, padx=10, pady=10)

Label(root, text="Password:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky=E)
password_entry = Entry(root, show="*", width=25)
password_entry.grid(row=1, column=1, padx=10, pady=10)

Button(root, text="Login", width=10).grid(row=2, column=1, pady=15, sticky=E)

root.mainloop()
