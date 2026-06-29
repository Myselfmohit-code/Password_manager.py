import random 
import string

passwords = {}

try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, password = line.strip().split(":")
            passwords[website] = password
except:
    pass

def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(12))
    return password


while True:
    print("\n----Password Manager----")
    print("1. Add password")
    print("2. View passwords")
    print("3. Exit")

    choice = input("Enter your choice:")

    if choice == '1':
        website = input("Enter website name:")
        password = generate_password()
        passwords[website] = password
        with open("passwords.txt", "a") as file:
            file.write(f"{website}:{password}\n")
        print(f"Password for {website} added successfully! Generated password: {password}")

    elif choice == '2':
        if not passwords:
            print("No passwords found.")
        else:
            print("Saved Passwords:")
            for website, password in passwords.items():
                print(f"Website: {website}, Password: {password}")

    elif choice == '3':
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

        