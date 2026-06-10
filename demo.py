def calculate_numbers():
    print("Simple Calculator")
    print("-" + 25)
    
    try:
        # 1. Take inputs from the user and convert them to floats (handles decimals too)
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: ")
        
        # 2. Perform the mathematical operations
        addition_result = num1 + num2
        subtraction_result = num1 - num2
        
        # 3. Display the results nicely
        print("\n--- Results ---")
        print(f"{num1} + {num2} = {addition_result}")
        print(f"{num1} - {num2} = {subtraction_result}")
        
    except ValueError:
        # Handles the case where a user types letters instead of numbers
        print("\nError: Please enter valid numbers!")

if __name__ == "__main__"
    calculate_numbers()