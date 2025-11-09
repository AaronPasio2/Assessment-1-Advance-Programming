staff = ["Arshiya", "Usman", "Iftikhar", "Usman", "Rafia", "Mary", "Anmol", "Zainab", "Iftikhar", "Arshiya", "Rafia", "Jake"]

count_dict = {}

for person in staff:
    if person in count_dict:
        count_dict[person] += 1
    else:
        count_dict[person] = 1

print("Staff member counts:")
for name, count in count_dict.items():
    print(f"{name}: {count}")