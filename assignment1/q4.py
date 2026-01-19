def remove_even(numbers):
    # Create a new list to store only odd numbers
    result = []
    
    # Loop through each number in the original list
    for n in numbers:
        # Check if the number is odd
        if n % 2 != 0:
            # Add odd number to the result list
            result.append(n)
    
    # Return the list without even numbers
    return result
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(remove_even(nums))
