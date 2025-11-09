numbers = [34, 12, 56, 7, 29, 3, 45, 21, 18, 9]

print("All numbers in the list:")
for num in numbers:
    print(num, end=" ")
print("\n")

print("Max value:", max(numbers))
print("Min value:", min(numbers))

print("Sorted (asc):", sorted(numbers))
print("Sorted (desc):", sorted(numbers, reverse=True))

numbers.append(50)
numbers.append(5)

print("After adding new elements:", numbers)
