continue_calc = True

while continue_calc:
    print("\n=== Calculator Menu ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulus")
    
    choice = input("\nSelect operation (1-5): ")
    
    if choice in ['1', '2', '3', '4', '5']:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        
        if choice == '1':
            answer = first + second
            print(f"\nResult: {first} + {second} = {answer}")
        elif choice == '2':
            answer = first - second
            print(f"\nResult: {first} - {second} = {answer}")
        elif choice == '3':
            answer = first * second
            print(f"\nResult: {first} × {second} = {answer}")
        elif choice == '4':
            if second != 0:
                answer = first / second
                print(f"\nResult: {first} ÷ {second} = {answer}")
            else:
                print("\nError: Cannot divide by zero!")
        elif choice == '5':
            answer = first % second
            print(f"\nResult: {first} % {second} = {answer}")
    else:
        print("\nInvalid choice! Please select 1-5.")
    
    again = input("\nPerform another calculation? (yes/no): ").lower()
    if again != 'yes':
        continue_calc = False
        print("\nThank you for using the calculator!")