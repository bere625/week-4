import re
def reverse_string(word):
    pattern = r'[^A-Za-z0-9]'
    word = re.sub(pattern, '', word)
    return word[::-1]
print(reverse_string("hello   "))
print(reverse_string("Python"))


# using for loop
def reverse_word(words):
    rev_word = ""
    for alphabet in words:
        rev_word = alphabet + rev_word
    return rev_word
print(reverse_word("hello"))
print(reverse_word("Python"))




   