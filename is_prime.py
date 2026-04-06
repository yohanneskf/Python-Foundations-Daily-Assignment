

def is_prime(number):
    if number <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    
    for i in range(2, number):
        if number % i == 0:
            return False  # Found a divisor, so not prime
    
    return True  # No divisors found → prime


# Example
num = int(input("Enter a number: "))    
if is_prime(num):
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")
