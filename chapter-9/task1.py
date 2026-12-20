from cryptography.fernet import Fernet
from pathlib import Path

KEY_FILE = Path("secret.key")
FOLDER = Path("practice-files").resolve()


def get_key():
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()

    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    return key


def get_file():
    filename = input("Enter filename: ").strip()
    file = FOLDER / filename

    if file.resolve().parent != FOLDER or file.is_symlink():
        raise ValueError("Use only files in practice-files")

    return file


def encrypt_file():
    file = get_file()

    if file.suffix != ".txt":
        raise ValueError("Select a practice text file")

    cipher = Fernet(get_key())
    data = file.read_bytes()
    encrypted = cipher.encrypt(data)

    output = file.with_name(file.name + ".enc")

    with output.open("xb") as f:
        f.write(encrypted)

    print("Encrypted file:", output.name)

    if cipher.decrypt(output.read_bytes()) == data:
        answer = input("Remove original test file? (yes/no): ")

        if answer.lower() == "yes":
            file.unlink()
            print("Original test file removed")


def decrypt_file():
    file = get_file()

    if not file.name.endswith(".txt.enc"):
        raise ValueError("Select an encrypted test file")

    cipher = Fernet(KEY_FILE.read_bytes())
    decrypted = cipher.decrypt(file.read_bytes())

    output = file.with_suffix("")

    with output.open("xb") as f:
        f.write(decrypted)

    print("Decrypted file:", output.name)


print("1. Encrypt file")
print("2. Decrypt file")

choice = input("Choose an option: ")

try:
    if choice == "1":
        encrypt_file()

    elif choice == "2":
        decrypt_file()

    else:
        print("Invalid option")

except Exception as error:
    print("Error:", error)
