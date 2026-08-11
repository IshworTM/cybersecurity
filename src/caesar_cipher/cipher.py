SKIP = 6
word = input(">> ").upper()

def cipher(word):
    keys = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher_text = ""
    for ch in word:
        if ch in keys:
            cipher_text += keys[(keys.index(ch) + SKIP) % 26]
        else:
            cipher_text += ch
    return cipher_text.lower()

print(cipher(word))