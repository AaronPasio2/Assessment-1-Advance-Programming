num = 1
while num <= 10:
    print(f"Multiplication table of : {num}")
    
    counter = 1
    while counter <= 10:
        result = num * counter
        print(f"{num} x {counter} = {result}")
        counter += 1
    
    print()  
    num += 1