import hashlib
from pathlib import Path

FOLDER = Path("hash-files")
HASH_FILE = Path("hashes.txt")


def calculate_hash(file):
    return hashlib.sha256(
        file.read_bytes()
    ).hexdigest()


def save_hashes():
    with HASH_FILE.open("w") as f:
        for file in sorted(FOLDER.iterdir()):
            if file.is_file():
                file_hash = calculate_hash(file)
                f.write(f"{file.name} {file_hash}\n")

    print("Hashes saved successfully")


def compare_hashes():
    if not HASH_FILE.exists():
        print("Please save hashes first")
        return

    with HASH_FILE.open("r") as f:
        for line in f:
            filename, old_hash = line.strip().rsplit(" ", 1)

            file = FOLDER / filename

            if not file.exists():
                print(filename, "- Missing")
                continue

            new_hash = calculate_hash(file)

            if old_hash == new_hash:
                print(filename, "- Unchanged")
            else:
                print(filename, "- Modified")


print("1. Save original hashes")
print("2. Check file integrity")

choice = input("Choose an option: ")

try:
    if choice == "1":
        save_hashes()

    elif choice == "2":
        compare_hashes()

    else:
        print("Invalid option")

except (OSError, ValueError) as error:
    print("Error:", error)
