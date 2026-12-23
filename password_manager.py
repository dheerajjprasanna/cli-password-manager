import os
import json
import random
import string
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"

def load_or_generate_key():
    """Loads the encryption key or creates a new one if it doesn't exist."""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
    else:
        with open(KEY_FILE, "rb") as key_file:
            key = key_file.read()
    return Fernet(key)

def generate_password(length=16):
    """Generates a strong random password."""
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    return "".join(random.choice(characters) for _ in range(length))

def save_password(fernet, service, username, password):
    """Encrypts and saves a password entry to a JSON file."""
    data = {}
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

    encrypted_password = fernet.encrypt(password.encode()).decode()
    data[service.lower()] = {
        "username": username,
        "password": encrypted_password
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)
    print(f"\nPassword for '{service}' saved securely!")

def retrieve_password(fernet, service):
    """Retrieves and decrypts a saved password."""
    if not os.path.exists(DATA_FILE):
        print("\nNo passwords saved yet.")
        return

    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    entry = data.get(service.lower())
    if entry:
        decrypted_password = fernet.decrypt(entry["password"].encode()).decode()
        print(f"\nService:  {service}")
        print(f"Username: {entry['username']}")
        print(f"Password: {decrypted_password}")
    else:
        print(f"\nNo entry found for '{service}'.")

def main():
    fernet = load_or_generate_key()

    while True:
        print("\n--- CLI Password Manager ---")
        print("1. Generate & Save a New Password")
        print("2. Retrieve a Saved Password")
        print("3. Exit")
        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            service = input("Enter website/service name: ").strip()
            username = input("Enter username/email: ").strip()
            custom = input("Generate random password? (y/n): ").strip().lower()

            if custom == "y":
                password = generate_password()
                print(f"Generated Password: {password}")
            else:
                password = input("Enter your custom password: ").strip()

            save_password(fernet, service, username, password)

        elif choice == "2":
            service = input("Enter website/service name to look up: ").strip()
            retrieve_password(fernet, service)

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
