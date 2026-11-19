students = [
    ("st1", 19, 5),
    ("st2", 20, 3.2),
    ("st3", 18, 4.5),
    ("st4", 21, 4.9),
]
print(f"{'id':>8}{'age':>8}{'score':>8}")
print("-"*24)
for line in students:
    print(f'{line[0]:>8}{line[1]:>8}{line[2]:>8}')
print("-"*24)