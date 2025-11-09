import tkinter as tk

main_window = tk.Tk()
main_window.title("GUI Pack Example")
main_window.geometry("190x80")
main_window.config(bg="#e0e0e0")

labelA = tk.Label(main_window, text="A", bg="red", bd=6, relief="ridge")
labelA.pack(fill="x", side="top", anchor="center", expand=1)

bottom_container1 = tk.Frame(main_window, bg="#e0e0e0")
bottom_container1.pack(side="bottom", anchor="n", fill="x")

bottom_container2 = tk.Frame(main_window, bg="#e0e0e0")
bottom_container2.pack(side="bottom", anchor="s", fill="x")

labelD = tk.Label(bottom_container2, text="D", bg="white", width=13)
labelD.pack(anchor="center", side="right")

labelC = tk.Label(bottom_container2, text="C", bg="blue", width=13)
labelC.pack(anchor="center")

labelB = tk.Label(bottom_container1, text="B", bg="yellow", bd=5, relief="raised", width=13)
labelB.pack(side="bottom", anchor="center")

main_window.mainloop()