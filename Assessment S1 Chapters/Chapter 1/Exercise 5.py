counter = 0

while True:
    choice = input("Do you want to continue? (Y/N): ").strip().upper()
    counter += 1  
    if choice != "Y":
        break

print("The loop executed", counter, "times.")