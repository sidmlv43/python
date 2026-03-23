# if a word contains at least 3 characters, remove the first letter and append it to the end of the word.
# else reverse the word

def encode(word):
    if len(word) >= 3:
        return word[1:] + word[0]
    return word[::-1]
    



def decode(word):
    if len(word) < 3:
        return word[::-1]
    return word[-1] + word[:-1:]



encoded = encode("Hi!")
print(encoded)
decoded = decode(encoded)
print(decoded)