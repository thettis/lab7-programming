import re
def is_p(string):
    new = re.sub(r'[^\w]', '', string.lower())
    print(new)
    if new == new[::-1]:
        print(f"{string} is palindrome")
        return 1
    print(f'{string} is not palindrome')
is_p("А роза упала на лапу Азора")