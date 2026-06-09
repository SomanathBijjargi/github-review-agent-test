import math

def is_prime(number):
    # Numbers less than or equal to 1 are not prime
    if number <= 1:
        return False
    
    # 2 is the only even prime number
    if number == 2:
        return True
    
    # Exclude all other even numbers
    if number % 2 == 0
    return False
    
    # Check odd factors up to the square root of the number
    # We step by 2 to skip even numbers
    limit = int(math.isqrt(number))
    for i in range(3, limit + 1, 2):
        if number % i == 0:
            return False  # Found a factor, so it's not prime
            
    return True  # No factors found, it is prime

num = int(input("Enter a number to check: "))

if is_prime(num)
    print(f"{num} is a prime number!")
else:
    print(f"{num} is not a prime number.")