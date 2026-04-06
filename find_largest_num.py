def find_largest(numbers):
    largest = numbers[0]  # Assume first number is largest
    
    for num in numbers:
        if num > largest:
            largest = num  # Update if we find a bigger number
    
    return largest


# Take input from user
user_input = input("Enter numbers separated by spaces: ")

# Convert input string into a list of integers
nums = list(map(int, user_input.split()))

# Output result
print("Largest number is:", find_largest(nums))