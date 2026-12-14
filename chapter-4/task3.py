incidents = []
def add_incident():
    incident = input("Enter incident: ")
    incidents.append(incident)
def show_incidents():
    for index, incident in enumerate(incidents, start=1):
        print(f"{index}:{incident}")
def remove_incident():
    show_incidents()

    try:
        number = int(input("Enter incident number to remove: "))

        if 1 <= number <= len(incidents):
            incidents.pop(number - 1)
            print("Incident removed successfully")
        else:
            print("Invalid incident number")

    except ValueError:
        print("Please enter a valid number")


def save_incidents():
    filename = input("Enter filename: ")

    with open(filename, "w") as file:
        for incident in incidents:
            file.write(incident + "\n")

    print("Incidents saved successfully")


while True:
    print("\n--- Incident Manager ---")
    print("1. Add incident")
    print("2. Show incidents")
    print("3. Remove incident")
    print("4. Save incidents")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_incident()
    elif choice == "2":
        show_incidents()
    elif choice == "3":
        remove_incident()
    elif choice == "4":
        save_incidents()
    elif choice == "5":
        break
    else:
        print("Invalid choice")