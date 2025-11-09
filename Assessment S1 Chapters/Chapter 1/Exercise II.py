number = input("Enter a number: ")

total = 0
digit_list = []

for digit in number:
    if digit.isdigit():
        total += int(digit)
        digit_list.append(digit)

print(f"\nDigits: {' + '.join(digit_list)}")
print(f"Sum: {total}")