def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    if contacts.get(name):
        contacts[name] = phone
        return "Contact changed."
    else:
        return "Contact not found."

def check_contact(args, contacts):
    name = " ".join(args)
    print(name)
    return contacts.get(name, "Contact not found.")

#function to check for errors
def check_for_value_error(func, *args):
    try:
        return func(*args)
    except (ValueError, TypeError) as e:
        return f"Error. Please make sure to use correct values: {e}"

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Goodbye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(check_for_value_error(add_contact, args, contacts))
        elif command == "change":
            print(check_for_value_error(change_contact, args, contacts))
        elif command == "phone":
            print(check_for_value_error(check_contact, args, contacts))
        elif command == "all":
            print(contacts)
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
