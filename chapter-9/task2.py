import argparse
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken


def encrypt_file(key, file):
    cipher = Fernet(key)

    data = file.read_bytes()
    encrypted = cipher.encrypt(data)

    output = file.with_name(file.name + ".enc")

    with output.open("xb") as f:
        f.write(encrypted)

    print("Encrypted file:", output)


def decrypt_file(key, file):
    cipher = Fernet(key)

    data = file.read_bytes()
    decrypted = cipher.decrypt(data)

    output = file.with_suffix("")

    if output.exists():
        output = output.with_name(
            output.stem + ".restored" + output.suffix
        )

    with output.open("xb") as f:
        f.write(decrypted)

    print("Decrypted file:", output)


parser = argparse.ArgumentParser(
    description="Symmetric encryption tool"
)

parser.add_argument(
    "mode",
    choices=["encrypt", "decrypt"]
)

parser.add_argument("keyfile")
parser.add_argument("filename")

args = parser.parse_args()

try:
    key = Path(args.keyfile).read_bytes()
    file = Path(args.filename)

    if args.mode == "encrypt":
        encrypt_file(key, file)

    elif args.mode == "decrypt":
        decrypt_file(key, file)

except InvalidToken:
    print("Error: Incorrect key or invalid encrypted file")

except (OSError, ValueError) as error:
    print("Error:", error)