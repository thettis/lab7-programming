def vigenere_encrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result = result + chr(shifted)
            key_index = key_index + 1
        else:
            result = result + char

    return result


def vigenere_decrypt(text, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('a')
            shifted = (ord(char) - base - shift) % 26 + base
            result = result + chr(shifted)
            key_index = key_index + 1
        else:
            result = result + char

    return result


text = "Hello, World!"
key = "key"
encrypted = vigenere_encrypt(text, key)
print("Зашифровано:", encrypted)
print("Расшифровано:", vigenere_decrypt(encrypted, key))
