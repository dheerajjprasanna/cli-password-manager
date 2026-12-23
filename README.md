# CLI Password Generator & Manager

A command-line password manager built with Python that generates strong randomized passwords and stores credentials locally using symmetric encryption (`Fernet`).

## Features
- **Strong Password Generation:** Creates 16-character passwords combining uppercase, lowercase, numbers, and symbols.
- **Encrypted Storage:** Uses the `cryptography` library to encrypt passwords before writing them to `passwords.json`.
- **Quick Lookup:** Instantly decrypts and retrieves credentials by service name.

## Installation & Usage
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd cli-password-manager
   ```
2. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python password_manager.py
   ```
