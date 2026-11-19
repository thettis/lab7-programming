import re

text = "Привет, мир! Весь МИР прекрасен."
old = "мир"
new = "планета"

def f(text, old, new):
    pattern = r'\b' + re.escape(old) + r'\b'
    return re.sub(pattern, new, text, flags=re.IGNORECASE)
print(f(text, old, new))
