from cryptography.fernet import Fernet
import os


# Generate a key and write it to a file (Only run once to create a key)
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

# Load the encryption key from the file
def load_key():
    return open("secret.key", "rb").read()

# Encrypt a password
def encrypt_password(password):
    key = load_key()
    fernet = Fernet(key)
    encrypted_password = fernet.encrypt(password.encode())
    return encrypted_password

# Decrypt a password
def decrypt_password(encrypted_password):
    key = load_key()
    fernet = Fernet(key)
    decrypted_password = fernet.decrypt(encrypted_password).decode()
    return decrypted_password

# Store a password in a file
def store_password(account, username, password):
    encrypted_password = encrypt_password(password)
    with open("passwords.txt", "a") as f:
        f.write(f"{account},{username},{encrypted_password.decode()}\n")
    print("Password stored successfully!")

# Retrieve a password
def retrieve_password(account):
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
            stored_account, username, encrypted_password = line.strip().split(",")
            if stored_account == account:
                decrypted_password = decrypt_password(encrypted_password.encode())
                print(f"Account: {account}\nUsername: {username}\nPassword: {decrypted_password}")
                return
    print("Account not found!")

# Main function to run the password manager
def password_manager():
    if not os.path.exists("secret.key"):
        generate_key()  # Generate key only if it doesn't exist

    while True:
        print("\nPassword Manager")
        print("1. Store a new password")
        print("2. Retrieve a password")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            account = input("Enter the account name (e.g., Google, Facebook): ")
            username = input("Enter the username: ")
            password = input("Enter the password: ")
            store_password(account, username, password)

        elif choice == "2":
            account = input("Enter the account name to retrieve the password: ")
            retrieve_password(account)

        elif choice == "3":
            print("Exiting password manager.")
            break

        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    password_manager()

