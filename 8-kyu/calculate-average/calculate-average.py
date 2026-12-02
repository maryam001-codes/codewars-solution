def find_average(numbers):
    total = 0
​
    if len(numbers) == 0:
        return 0
​
    for num in numbers:
        total += num
​
    return total / len(numbers)