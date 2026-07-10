import re


class ContactBook:
    def __init__(self):
        self.phone_book = {}

    def add_contact(self, name, **numbers):
        valid_name = self.is_name(name)
        valid_numbers = True
        for n in numbers.values():
            if not self.is_number(n):
                valid_numbers = False
                break
        if not valid_name or not valid_numbers:
            print("Name or number not valid.")
            return

        print("\nDone")
        self.phone_book.update({name: numbers.values()})

    def get_contact(self, name):
        valid_name = self.is_name(name, "exist")
        if not valid_name:
            print("Name not valid.")
            return
        print("\nDone")
        return self.phone_book.get(name)

    def delete(self, name):
        valid_name = self.is_name(name)
        if not valid_name:
            print("Name not valid.")
            return
        print("\nDone")
        del self.phone_book[name]

    def is_name(self, name, get=""):
        if type(name) is not str or name.isdigit():
            return False
        elif get != "":
            return name in self.phone_book
        return True

    def is_number(self, number):
        pattern = re.compile(r"^\d{3}-\d{3}-\d{4}$")

        if pattern.match(number) is None:
            return False

        return True
