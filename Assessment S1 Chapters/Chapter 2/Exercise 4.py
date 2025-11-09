from tkinter import *

root = Tk()
root.title("Student Management System")
root.geometry("400x800")
root.configure(bg="white")
root.resizable(False, False)

header_frame = Frame(root, bg="#2d2d4f", height=80)
header_frame.pack(fill=X)
header_frame.pack_propagate(False)

Label(header_frame, text="BATH SPA\nUNIVERSITY", font=("Arial", 14, "bold"),
      bg="#2d2d4f", fg="white", justify=LEFT).place(x=20, y=15)
Label(header_frame, text="|", font=("Arial", 28, "bold"),
      bg="#2d2d4f", fg="white").place(x=170, y=10)
Label(header_frame, text="RAK\nCAMPUS", font=("Arial", 14, "bold"),
      bg="#2d2d4f", fg="white", justify=LEFT).place(x=210, y=15)

Label(root, text="Student Management System", font=("Arial", 12, "bold"), bg="white").pack(pady=(10, 0))
Label(root, text="New Student Registration", font=("Arial", 10), bg="white").pack(pady=(0, 10))

Label(root, text="Student Name", bg="white").pack(anchor=W, padx=20)
Entry(root, width=40).pack(padx=20, pady=2)

Label(root, text="Mobile Number", bg="white").pack(anchor=W, padx=20)
Entry(root, width=40).pack(padx=20, pady=2)

Label(root, text="Email Id", bg="white").pack(anchor=W, padx=20)
Entry(root, width=40).pack(padx=20, pady=2)

Label(root, text="Home Address", bg="white").pack(anchor=W, padx=20)
Entry(root, width=40).pack(padx=20, pady=2)

Label(root, text="Gender", bg="white").pack(anchor=W, padx=20)
gender = StringVar(value="Select")
OptionMenu(root, gender, "Male", "Female", "Other").pack(padx=20, pady=5)

Label(root, text="Course Enrolled", bg="white").pack(anchor=W, padx=20)
course = StringVar()
Radiobutton(root, text="BSc CC", variable=course, value="CC", bg="white").pack(anchor=W, padx=40)
Radiobutton(root, text="BSc CY", variable=course, value="CY", bg="white").pack(anchor=W, padx=40)
Radiobutton(root, text="BSc PSY", variable=course, value="PSY", bg="white").pack(anchor=W, padx=40)
Radiobutton(root, text="BA & BM", variable=course, value="BAM", bg="white").pack(anchor=W, padx=40)

Label(root, text="Languages known", bg="white").pack(anchor=W, padx=20)
Checkbutton(root, text="English", bg="white").pack(anchor=W, padx=40)
Checkbutton(root, text="Tagalog", bg="white").pack(anchor=W, padx=40)
Checkbutton(root, text="Hindi/Urdu", bg="white").pack(anchor=W, padx=40)

Label(root, text="Rate your English communication skills", bg="white").pack(anchor=W, padx=20, pady=(10, 0))
Scale(root, from_=0, to=10, orient=HORIZONTAL, bg="white").pack(fill=X, padx=30, pady=5)

frame = Frame(root, bg="white")
frame.pack(pady=15)
Button(frame, text="Submit", bg="#0b0b33", fg="white", width=10).grid(row=0, column=0, padx=10)
Button(frame, text="Clear", bg="#0b0b33", fg="white", width=10).grid(row=0, column=1, padx=10)

root.mainloop()
