def move_zeros(nums):
    result = []
    zero_count = 0

    for n in nums:
        if n != 0:
            result.append(n)   
        else:
            zero_count += 1 
    result.extend([0] * zero_count)
    return result
numbers = [0, 2, 0, 5, 0, 3, 1]
output = move_zeros(numbers)
print(output)
