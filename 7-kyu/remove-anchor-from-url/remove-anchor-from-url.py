def remove_url_anchor(url):
    result = ""
​
    for char in url:
        if char == "#":
            break
        result += char
​
    return result