def palindrome(word):
    text= ""

    for ch in word:
        if ch.isalnum():
            text += ch.lower()

    return text == text[::-1]


word = "was it a car or a cat i saw"
print(palindrome(word))