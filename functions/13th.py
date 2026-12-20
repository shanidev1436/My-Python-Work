
def find_vowels(name):
    vowels = "aeiou"

    for letter in name.lower():
        if letter in vowels:
            print(letter)

find_vowels("Karachi")