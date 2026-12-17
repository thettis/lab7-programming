import re

s = 'Всем привет привет привет. Как дела дела? Что делаешь?'
words = [w.lower() for w in re.findall(r'\w+', s)]

freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

top_10 = sorted(freq.items(), key=lambda x: x[1], reverse=True)
for word, count in top_10:
    print(f'{word}:{count}')
