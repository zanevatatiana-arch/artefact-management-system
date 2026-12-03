"""Artefact Management System for Local Heritage Community."""
artefacts = []
VALID_CONDITIONS = ("Good", "Damaged", "Under Repair")


def get_required_text(prompt):
    """Ask again if the user enters an empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def find_artefact(name):
    """Find an artefact by its name, ignoring capital letters."""
    for artefact in artefacts:
        if artefact["name"].lower() == name.lower():
            return artefact
    return None


def add_artefact():
    print("\n--- Add New Artefact ---")
    name = get_required_text("Artefact name: ")
    if find_artefact(name) is not None:
        print("An artefact with this name already exists.")
        return
    category = get_required_text("Category: ")
    location = get_required_text("Location: ")
    print("Choose condition: 1. Good  2. Damaged  3. Under Repair")
    while True:
        condition_choice = input("Condition (1-3): ").strip()
        if condition_choice in ("1", "2", "3"):
            condition = VALID_CONDITIONS[int(condition_choice) - 1]
            break
        print("Invalid condition. Enter 1, 2 or 3.")
    artefacts.append({"name": name, "category": category, "location": location, "condition": condition})
    print("Artefact added successfully.")


def update_condition():
    print("\n--- Update Artefact Condition ---")
    name = get_required_text("Enter artefact name: ")
    artefact = find_artefact(name)
    if artefact is None:
        print("Artefact not found.")
        return
    print("Current condition:", artefact["condition"])
    print("Choose new condition: 1. Good  2. Damaged  3. Under Repair")
    while True:
        choice = input("New condition (1-3): ").strip()
        if choice in ("1", "2", "3"):
            artefact["condition"] = VALID_CONDITIONS[int(choice) - 1]
            print("Condition updated successfully.")
            return
        print("Invalid condition. Enter 1, 2 or 3.")


def view_artefacts():
    print("\n--- All Artefacts ---")
    if not artefacts:
        print("No artefacts have been added yet.")
        return
    for number, artefact in enumerate(artefacts, start=1):
        print(f"\nArtefact {number}")
        print("Name:", artefact["name"])
        print("Category:", artefact["category"])
        print("Location:", artefact["location"])
        print("Condition:", artefact["condition"])


def search_artefact():
    print("\n--- Search Artefact ---")
    name = get_required_text("Enter artefact name: ")
    artefact = find_artefact(name)
    if artefact is None:
        print("Artefact not found.")
    else:
        print("Name:", artefact["name"])
        print("Category:", artefact["category"])
        print("Location:", artefact["location"])
        print("Condition:", artefact["condition"])


def main():
    while True:
        print("\n=== Artefact Management System ===")
        print("1. Add New Artefact")
        print("2. Update Artefact Condition")
        print("3. View All Artefacts")
        print("4. Search Artefact")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_artefact()
        elif choice == "2":
            update_condition()
        elif choice == "3":
            view_artefacts()
        elif choice == "4":
            search_artefact()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
