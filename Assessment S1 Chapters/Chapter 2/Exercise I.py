import tkinter as tk

window = tk.Tk()
window.title("Character Counter")
window.geometry("500x400")
window.resizable(False, False)

def count_letters_vowels_consonants():
    text = entry_text.get()
    
    letters = sum(1 for c in text if c.isalpha())
    
    vowels = sum(1 for c in text.lower() if c in "aeiou")

    consonants = sum(1 for c in text.lower() if c.isalpha() and c not in "aeiou")
    
    special_chars = sum(1 for c in text if not c.isalnum() and not c.isspace())
    
    result_text = f"Total number of letters: {letters}\n"
    result_text += f"Number of vowels: {vowels}\n"
    result_text += f"Number of consonants: {consonants}\n"
    result_text += f"Number of special characters: {special_chars}"
    
    result_label.config(text=result_text)

tk.Label(window, text="Character Counter", font=("Arial", 18, "bold")).pack(pady=20)
tk.Label(window, text="Enter a word or sentence:", font=("Arial", 12)).pack(pady=10)

entry_text = tk.Entry(window, font=("Arial", 14), width=40)
entry_text.pack(pady=10)

tk.Button(window, text="Count Letters & Characters", command=count_letters_vowels_consonants,
          font=("Arial", 12), width=25).pack(pady=15)

result_label = tk.Label(window, text="Results will appear here", font=("Arial", 12), justify="left")
result_label.pack(pady=20)

window.mainloop()
