"""A simple diary program with JSON storage."""
import json
from datetime import datetime


class Entry:  # pylint: disable=too-few-public-methods
    """Represents a diary entry."""
    def __init__(self, text, date=None):
        self.text = text
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M")

def to_dict(self):
    """Convert the entry to a dictionary."""
    return {"text": self.text, "date": self.date}


class Diary:
    """Manages diary entries."""
    def __init__(self, filename="dagbok.json"):
        self.filename = filename
        self.entries = []
        self.load_entries()

    def load_entries(self):
        """Load entries from the JSON file."""
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.entries = [
                    Entry(item["text"], item["date"]) for item in data
                ]
        except FileNotFoundError:
            self.entries = []

    def save_entries(self):
        """Save entries to the JSON file."""
        data = [entry.to_dict() for entry in self.entries]
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def add_entry(self, text):
        """Add a new diary entry."""
        self.entries.append(Entry(text))
        self.save_entries()
        print("Inlägget har sparats.")

    def show_entries(self):
        """Display all diary entries."""
        if not self.entries:
            print("Dagboken är tom.")
            return

        for number, entry in enumerate(self.entries, start=1):
            print(f"\n{number}. {entry.date}")
            print(entry.text)

    def search_entries(self, search_term):
        """Search for matching diary entries."""
        results = [
            entry for entry in self.entries
            if search_term.lower() in entry.text.lower()
        ]

        if not results:
            print("Inga inlägg hittades.")
            return

        for entry in results:
            print(f"\n{entry.date}")
            print(entry.text)

    def delete_entry(self, number):
        """Delete a diary entry by its number."""
        if 1 <= number <= len(self.entries):
            removed = self.entries.pop(number - 1)
            self.save_entries()
            print(f"Inlägget från {removed.date} har raderats.")
        else:
            print("Ogiltigt nummer.")


diary = Diary()

while True:
    print("\n--- Dagbok ---")
    print("1. Lägg till inlägg")
    print("2. Visa alla inlägg")
    print("3. Sök efter inlägg")
    print("4. Radera inlägg")
    print("5. Avsluta")

    choice = input("Välj ett alternativ: ")

    if choice == "1":
        entry_text = input("Skriv ditt inlägg: ")
        diary.add_entry(entry_text)

    elif choice == "2":
        diary.show_entries()

    elif choice == "3":
        query = input("Sök efter: ")
        diary.search_entries(query)

    elif choice == "4":
        diary.show_entries()
        if diary.entries:
            try:
                entry_number = int(input("Ange numret på inlägget du vill radera: "))
                diary.delete_entry(entry_number)
            except ValueError:
                print("Ange ett heltal.")

    elif choice == "5":
        print("Dagboken avslutas.")
        break

    else:
        print("Ogiltigt val. Försök igen.")
