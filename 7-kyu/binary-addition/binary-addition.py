def add_binary(a,b):
    num = a + b
    result = ""
​
    if num == 0:
        return "0"
​
    while num > 0:
        remainder = num % 2
        result = str(remainder) + result
        num //= 2
​
    return result