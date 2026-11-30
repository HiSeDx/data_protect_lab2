ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# зсув Цезаря, тільки для i-ї букви зсуваю на shift + i
def caesar_shift(message, shift):
    result = ""
    for i in range(len(message)):
        pos = ALPHABET.index(message[i])
        result += ALPHABET[(pos + shift + i) % 26]  # % 26 щоб після Z йшло знову A
    return result


# зворотній зсув - те саме, тільки віднімаю
def caesar_unshift(message, shift):
    result = ""
    for i in range(len(message)):
        pos = ALPHABET.index(message[i])
        result += ALPHABET[(pos - shift - i) % 26]
    return result


# заміна через ротор: буква A -> rotor[0], B -> rotor[1] і т.д.
def rotor_forward(message, rotor):
    result = ""
    for ch in message:
        result += rotor[ALPHABET.index(ch)]
    return result


# зворотня заміна: шукаю букву в роторі і беру букву алфавіту на тому ж місці
def rotor_backward(message, rotor):
    result = ""
    for ch in message:
        result += ALPHABET[rotor.index(ch)]
    return result


def encode(message, shift, rotors):
    text = caesar_shift(message, shift)
    # проганяю через ротори по порядку 0, 1, 2
    for rotor in rotors:
        text = rotor_forward(text, rotor)
    return text


def decode(cipher, shift, rotors):
    text = cipher
    # ротори в зворотньому порядку 2, 1, 0
    for rotor in reversed(rotors):
        text = rotor_backward(text, rotor)
    return caesar_unshift(text, shift)


operation = input().strip()
shift = int(input())
rotors = []
for i in range(3):
    rotors.append(input().strip())
message = input().strip()

if operation == "ENCODE":
    print(encode(message, shift, rotors))
else:
    print(decode(message, shift, rotors))
