example = '{ "name": "ivan", "number": 21}'


def check_json(text):
    text = text.strip()
    if (text.startswith('{')) + (text.endswith('}')) < 2:
        return False
    in_text = text[1:-1].strip()

    if in_text == '':
        return True
    pairs = in_text.split(',')
    for pair in pairs:
        if pair.count(':') != 1:
            return False
        key, value = pair.split(':')
        key = key.strip()
        value = value.strip()
        pr_key = len(key) >= 3 and key.startswith('"') and key.endswith('"')
        pr_str = len(value) >= 2 and value.startswith('"') and value.endswith('"')
        pr_num = value.lstrip("-").replace(".", "", 1).replace("-", "").isdigit()
        pr_bool = value in ["true", "false", "null"]
        if not (pr_key and (pr_bool or pr_num or pr_str)):
            return False
    return True


print(check_json(example))
print(check_json('{ "name": "ivan", "number": 21'))   # нет закрывающей скобки
print(check_json('{ "name" "ivan" }'))                 # нет двоеточия
print(check_json('{ }'))                               # пустой объект
