def correct(s):
    result = ""
​
    for char in s:
        if char == "5":
            result += "S"
        elif char == "0":
            result += "O"
        elif char == "1":
            result += "I"
        else:
            result += char
​
    return result