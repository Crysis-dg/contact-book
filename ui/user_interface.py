from logic.contact_book import ContactBook
import sys


def user_interface(n="Dave"):
    contact_book = ContactBook()

    def ui():
        nonlocal n
        should_loop = True

        print(f"\nHello {n.capitalize()}! 👋")

        while should_loop:
            selection = input(
                "\nPhonebook: \n\nSelect 1 to add a contect\n2 to receive the number of a contact\n3 to remove a contact\nor x to exit the phonebook\n\n"
            )

            if selection not in ["1", "2", "3", "x"]:
                print("\nNot a valid option")
                continue

            match selection:
                case "1":
                    name = input("Enter the name: ")
                    num = input("Enter the home phone number (with hyphens): ")
                    num2 = input(
                        "Enter a work phone number or enter if not applicable (with hyphens): "
                    )

                    if num2 == "":
                        contact_book.add_contact(name, home=num)
                        continue
                    else:
                        contact_book.add_contact(name, home=num, work=num2)
                        continue
                case "2":
                    name = input("Enter the name: ")
                    numbers = contact_book.get_contact(name)
                    if numbers is None:
                        continue
                    num_text = "\n"
                    for num in numbers:
                        num_text += f":{num}\n"
                    print(num_text)
                    continue
                case "3":
                    name = input("Enter the name: ")
                    contact_book.delete(name)
                    continue
                case "x":
                    sys.exit(f"Goodbye {n.capitalize()}. 👋\n\n")

    return ui
