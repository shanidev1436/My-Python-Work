def palindrome(word):

    if word.lower() == word.lower()[::-1]:
        print("Palindrome")

    else:
        print("Not Palindrome")


palindrome("Lahore")
palindrome("Madam")