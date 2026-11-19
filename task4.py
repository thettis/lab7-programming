import re
def email(em):
    pat = r'^[\w.+-]+@[\w-]+\.[\w.-]+$'
    return bool(re.match(pat,em))
em = 'example@gmail.com'

def phone(n):
    pat = r'^\+?\d[\d\s()-]{9,}$'
    return bool(re.match(pat, n))
n = "+7 (987) 654-32-10"

def url(link):
    pat = r'^https?://[\w.-]+\.[a-z]{2,}(/[\w./-]*)?$'
    return bool(re.match(pat, link))
link = "https://web.telegram.org"

print(f'{em} is valid')if email(em)else print(f'{em} is invalid')
print(f'{n} is valid')if phone(n)else print(f'{n} is invalid')
print(f'{link} is valid')if url(link)else print(f'{link} is invalid')
