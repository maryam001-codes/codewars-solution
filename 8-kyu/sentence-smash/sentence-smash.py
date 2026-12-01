def smash(words):
    result = ""
    for word in words:
        if result == "":
            result = word
        else:
            result += " " + word
    return result
            
        
    