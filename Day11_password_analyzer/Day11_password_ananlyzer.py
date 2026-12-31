print("===== PASSWORD CHARACTER ANALYZER =====")

password = input("Enter a test password: ")

uppercase_count = 0
lowercase_count = 0
digits_count = 0
special_count = 0

for char in password:
    if char.isupper():
        uppercase_count += 1
    elif char.islower():
        lowercase_count += 1
    elif char.isdigit():
        digits_count += 1
    elif char != " ":
        special_count += 1

print(f"Uppercase letters: {uppercase_count}")
print(f"Lowercase letters: {lowercase_count}")
print(f"Digits: {digits_count}")
print(f"Special characters: {special_count}")