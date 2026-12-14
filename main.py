def shift_letter(ch, shift):
    if 'A' <= ch <= 'Z':
        start = ord('A')
    elif 'a' <= ch <= 'z':
        start = ord('a')
    else:
        return ch
    position = ord(ch) - start
    new_position = (position + shift) % 26
    return chr(start + new_position)


def caesar_encrypt(text, key):
    result = ""
    for ch in text:
        result += shift_letter(ch, key)
    return result


def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)






def clean_key(key):
    result = ""
    for ch in key:
        if ch.isalpha() and ch.isascii():
            result += ch.upper()
    if result == "":
        raise ValueError("Vigenere key must have at least one letter")
    return result



def vigenere(text, key, sign):
    key = clean_key(key)
    result = ""
    i = 0  # index in the key, moves only on letters
    for ch in text:
        if ch.isalpha() and ch.isascii():
            shift = ord(key[i % len(key)]) - ord('A')
            result += shift_letter(ch, shift * sign)
            i += 1
        else:
            result += ch
    return result


def vigenere_encrypt(text, key):
    return vigenere(text, key, 1)


def vigenere_decrypt(text, key):
    return vigenere(text, key, -1)




def do_task(cipher, mode, key, text):
    if cipher == "caesar":
        try:
            key = int(key)
        except ValueError:
            raise ValueError("Caesar key must be a number")
        if mode == "encrypt":
            return caesar_encrypt(text, key)
        return caesar_decrypt(text, key)
    if cipher == "vigenere":
        if mode == "encrypt":
            return vigenere_encrypt(text, key)
        return vigenere_decrypt(text, key)
    raise ValueError("Unknown cipher")



def read_task(path):
    f = open(path, "r", encoding="utf-8")
    lines = f.read().split("\n")
    f.close()
    cipher = lines[0].strip()
    mode = lines[1].strip()
    key = lines[2].strip()
    text = "\n".join(lines[3:])
    return cipher, mode, key, text


def write_result(path, text):
    f = open(path, "w", encoding="utf-8")
    f.write(text)
    f.close()



def show_menu():
    print()
    print("1 - Encrypt text")
    print("2 - Decrypt text")
    print("3 - Encrypt / decrypt from file")
    print("0 - Exit")


def text_mode(mode):
    print("Cipher: 1 - Caesar, 2 - Vigenere")
    c = input("> ")
    if c == "1":
        cipher = "caesar"
    elif c == "2":
        cipher = "vigenere"
    else:
        print("Wrong choice")
        return
    text = input("Text: ")
    key = input("Key: ")
    try:
        print("Result:", do_task(cipher, mode, key, text))
    except ValueError as e:
        print("Error:", e)


def file_mode():
    in_path = input("Input file: ")
    out_path = input("Output file: ")
    try:
        cipher, mode, key, text = read_task(in_path)
        result = do_task(cipher, mode, key, text)
    except FileNotFoundError:
        print("File not found")
        return
    except ValueError as e:
        print("Error:", e)
        return
    write_result(out_path, result)
    print("Result:", result)
    print("Saved to", out_path)


def main():
    print("=== Caesar & Vigenere ===")
    while True:
        show_menu()
        choice = input("> ")
        if choice == "1":
            text_mode("encrypt")
        elif choice == "2":
            text_mode("decrypt")
        elif choice == "3":
            file_mode()
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Wrong choice")


if __name__ == "__main__":
    main()
