import tkinter as tk

root = tk.Tk()
root.title("GUI Pack Example")
root.geometry("300x200")

left_frame = tk.Frame(root, bd=5, relief="groove")
left_frame.pack(side="left", expand=True, fill="both")

right_frame = tk.Frame(root, bd=5, relief="groove")
right_frame.pack(side="right", expand=True, fill="both")

label_A = tk.Label(left_frame, text="A", bg="#1e2130", fg="white")
label_A.pack(side="top", expand=True, fill="both")

label_B = tk.Label(left_frame, text="B", bg="white", fg="#1e2130")
label_B.pack(side="bottom", expand=True, fill="both")

label_C = tk.Label(right_frame, text="C", bg="white", fg="#1e2130")
label_C.pack(side="top", expand=True, fill="both")

label_D = tk.Label(right_frame, text="D", bg="#1e2130", fg="white")
label_D.pack(side="bottom", expand=True, fill="both")

root.mainloop()
