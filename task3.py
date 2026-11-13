def shifr(string, k):
    res = []
    for c in string:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            ready = (ord(c) - base + k)%26 + base
            res.append(chr(ready))
        else: 
            res.append(c)
    return "".join(res)
print(shifr("Khoor zruog!", -3))