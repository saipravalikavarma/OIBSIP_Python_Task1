import random
import string

def generate_password():
    print(" Random Password Generator ")
    # password length
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Invalid password length")
            return
    except ValueError:
        print("Please enter a valid number")
        return
    # User preferences
    use_letters = input("Include letters? (yes/no): ").lower()
    use_numbers = input("Include numbers? (yes/no): ").lower()
    use_symbols = input("Include symbols? (yes/no): ").lower()
    characters = ""

    if use_letters == "yes":
        characters += string.ascii_letters   # a-z A-Z

    if use_numbers == "yes":
        characters += string.digits          # 0-9

    if use_symbols == "yes":
        characters += string.punctuation     # special characters

    # Validation check
    if characters == "":
        print("You must select at least one character type.")
        return

    # Password generation
    password = ""
    for _ in range(length):
        password += random.choice(characters)

    # Display result
    print("\nGenerated Password:", password)

# Calling function
generate_password()
