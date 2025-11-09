a = int(input("Enter First Number:"))
b = int(input("Enter Second Number:"))
c = int(input("Enter Third Number:"))

if a >= b and a >= c:
    print("The Largest Number Is:", a)
elif b >= a and b >= c:
    print("The Largest Number Is:", b)
else:
    print("The Largest Number Is:", c)
    