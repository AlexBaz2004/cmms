# Factorial calculation using a for loop

def factorial(n):
    """Return the factorial of a non-negative integer n."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def main():
    try:
        # Get user input
        num = int(input("Enter a non-negative integer: "))
        
        # Validate input
        if num < 0:
            print("Factorial is not defined for negative numbers.")
            return
        
        # Compute factorial
        fact = factorial(num)
        
        # Display result
        print(f"The factorial of {num} is {fact}")
    
    except ValueError:
        print("Invalid input. Please enter an integer.")

if __name__ == "__main__":
    main()