def find_largest(numbers):
    largest = numbers[0]  
    
    for num in numbers:
        if num > largest:
            largest = num  
    
    return largest



user_input = input("Enter numbers separated by spaces: ")


nums = list(map(int, user_input.split()))


print("Largest number is:", find_largest(nums))