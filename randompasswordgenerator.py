import string
import random

def generate_password(length=12, use_letters=True, use_digits=True, use_symbols=True):
    characters = ""
    if use_letters:
        characters += string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return "Error: No character set selected!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    try:
        length = int(input("Enter desired password length: "))
        
        print("Include letters? (y/n): ", end="")
        use_letters = input().lower() == "y"
        
        print("Include digits? (y/n): ", end="")
        use_digits = input().lower() == "y"
        
        print("Include symbols? (y/n): ", end="")
        use_symbols = input().lower() == "y"
        
        password = generate_password(length, use_letters, use_digits, use_symbols)
        print("\nGenerated Password:", password)
    except ValueError:
        print("Invalid input! Please enter numeric values for length.")

if __name__ == "__main__":
    main()