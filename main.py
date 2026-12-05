"""Menu-driven Time Capsule application."""
from datetime import datetime
from capsule_manager import CapsuleManager, DATE_FORMAT


def show_menu():
    print("\n===== TIME CAPSULE =====")
    print("1. Create a capsule")
    print("2. View all capsules")
    print("3. Open a capsule")
    print("4. Next capsule to unlock")
    print("5. Exit")


def create_capsule(manager):
    print("\nCreate a capsule")
    title = input("Enter title: ")
    message = input("Enter message: ")
    unlock_date = input("Enter unlock date (DD-MM-YYYY): ")
    try:
        manager.add_capsule(title, message, unlock_date)
        manager.save_capsules()
        print("Capsule sealed.")
    except ValueError as error:
        print(f"Error: {error}")


def view_capsules(manager):
    capsules = manager.get_all_capsules()
    if not capsules:
        print("No capsules saved yet.")
        return
    print("\nYour capsules:")
    for number, capsule in enumerate(capsules, start=1):
        print(
            f"{number}. {capsule['title']} | "
            f"Unlock date: {capsule['unlock_date']} | "
            f"Status: {capsule['status']}"
        )


def open_capsule(manager):
    title = input("Enter title: ")
    try:
        result = manager.open_capsule(title)
        if result["ready"]:
            print("\n===== CAPSULE MESSAGE =====")
            print(result["message"])
        else:
            days = result["days_remaining"]
            print(f"This capsule is locked. Come back in {days} days.")
    except LookupError as error:
        print(error)


def show_next_capsule(manager):
    capsule = manager.next_to_unlock()
    if capsule is None:
        print("There are no locked capsules.")
    else:
        print("Next capsule to unlock:")
        print(f"Title: {capsule.title}")
        print(f"Unlock date: {capsule.unlock_date.strftime(DATE_FORMAT)}")
        print(f"Days remaining: {capsule.days_remaining()}")


def main():
    try:
        manager = CapsuleManager()
    except (ValueError, OSError) as error:
        print(f"Could not load saved capsules: {error}")
        return

    print(f"Loaded {len(manager.capsules)} capsule(s).")
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            create_capsule(manager)
        elif choice == "2":
            view_capsules(manager)
        elif choice == "3":
            open_capsule(manager)
        elif choice == "4":
            show_next_capsule(manager)
        elif choice == "5":
            try:
                manager.save_capsules()
                print("Capsules saved. Goodbye!")
            except OSError as error:
                print(f"Could not save capsules: {error}")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
