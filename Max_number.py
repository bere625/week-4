def max_num(numbers):
    if not numbers:
        return None
    max_val = numbers[0]
    
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val

numbers = [50, 30, 10, 90, 15]
print(max_num(numbers)) 
