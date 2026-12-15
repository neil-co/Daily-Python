def student_registration(list):
    amount_of_students = int(input("How many students: "))

    for i in range(amount_of_students):
        student_name = input("Student name: ")

        list.append(student_name)

    print(f"\nStudents: {list}")
    return


def clear_list(list):
    print(f"Students: {list}")
    
    while True:
        choice = input("Do you want to clear the student list? (yes / no) : ").lower()

        if choice == "yes":
            print(f"Students: {list}")
            list.clear()
            return

        elif choice == "no":
            return

        print("Enter a valid choice.")


def main() -> None:
    inventory = ["Sword", "Shield", "Potion"]

    backup = inventory.copy()

    inventory.append("Bob")

    print(inventory)
    print(backup)

main()
