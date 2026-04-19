# Jeniel Dalongcas
# File Handling Program

def write_note():
    try:
        user_note = input("Type your note: ")
        with open("notes.txt", "w") as f:
            f.write(user_note)
        print("✔ Note successfully saved!\n")
    except Exception as err:
        print("Error while saving note:", err)


def read_notes():
    try:
        with open("notes.txt", "r") as f:
            data = f.read()
        print(" Saved Notes:")
        print(data + "\n")
    except FileNotFoundError:
        print("⚠ File does not exist!\n")


def append_note():
    try:
        extra_note = input("Add another note: ")
        with open("notes.txt", "a") as f:
            f.write("\n" + extra_note)
        print("✔ Note added successfully!\n")
    except Exception as err:
        print("Error while adding note:", err)


def show_menu():
    print("1 - Write Note (overwrite)")
    print("2 - Read Notes")
    print("3 - Add Note")
    print("4 - Exit")


while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        write_note()
    elif choice == "2":
        read_notes()
    elif choice == "3":
        append_note()
    elif choice == "4":
        print("Program ended.")
        break
    else:
        print("Invalid choice!\n")