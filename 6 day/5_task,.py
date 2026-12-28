def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None


print(safe_int("42"))     # 42
print(safe_int("-7"))     # -7
print(safe_int(" 15 "))   # 15
print(safe_int("abc"))    # None
print(safe_int("3.5"))    # None
print(safe_int(""))  
