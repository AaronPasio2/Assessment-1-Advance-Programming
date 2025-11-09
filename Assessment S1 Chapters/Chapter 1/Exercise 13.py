def list_product(numbers):
    p = 1
    for num in numbers:
        p *= num
    return p

nums = [2, 4, 6, 3]
result = list_product(nums)

print("List:", nums)
print("Product of list items:", result)
