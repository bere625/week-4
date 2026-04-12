
import string

def caesar_phiser(text, shift):
    alphabet = string.ascii_lowercase
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    table = str.maketrans(alphabet, shifted_alphabet)
    return text.lower().translate(table)

print(caesar_phiser("Bereket", 5)) 

