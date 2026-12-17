
import json
from datetime import datetime


class Entry:
    def __init__(self, text, date=None):
        self.text = text
        self.date = date or datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {"text": self.text, "date": self.date}


class Diary:
    def __init__(self, filename="dagbok.json"):
        self.filename = filename
        self.entries = []
        self.load_entries()

    def load_entries(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                self.entries = [
                    Entry(item["text"], item["date"]) for item in data
                ]
        except FileNotFoundError:
            self.entries = []

    def save_entries(self):
        data = [entry.to_dict() for entry in self.entries]
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def add_entry(self, text):
        self.entries.append(Entry(text))
        self.save_entries()
        print("Inlägget har sparats.")

    def show_entries(self):
        if not self.entries:
            print("Dagboken är tom.")
            return

        for number, entry in enumerate(self.entries, start=1):
            print(f"\n{number}. {entry.date}")
            print(entry.text)

    def search_entries(self, search_term):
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
        text = input("Skriv ditt inlägg: ")
        diary.add_entry(text)

    elif choice == "2":
        diary.show_entries()

    elif choice == "3":
        search_term = input("Sök efter: ")
        diary.search_entries(search_term)

    elif choice == "4":
        diary.show_entries()
        if diary.entries:
            try:
                number = int(input("Ange numret på inlägget du vill radera: "))
                diary.delete_entry(number)
            except ValueError:
                print("Ange ett heltal.")

    elif choice == "5":
        print("Dagboken avslutas.")
        break

    else:
        print("Ogiltigt val. Försök igen.")
