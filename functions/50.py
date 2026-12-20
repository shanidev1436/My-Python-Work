def check_password(p):

    if len(p) < 8:
        return "Weak: too short"

    elif not any(char.isdigit() for char in p):
        return "Weak: add a number"

    elif not any(char.isupper() for char in p):
        return "Weak: add a capital letter"

    else:
        return "Strong"


print(check_password("abc"))
print(check_password("abcdefgh"))
print(check_password("abcdefg1"))
print(check_password("Rohi2026x"))