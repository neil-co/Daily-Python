def add_product(array):
    product_name = input("Product name to add: ")

    array.append(product_name)
    return


def clear_inventory(array):
    print(f"Inventory: {array}")

    input_choice = input("Do you want to clear inventory? (yes / no): ").lower()
    
    if input_choice == "yes":
        array.clear()
        print("Inventory has been cleared.\n")
        return

    elif input_choice == "no":
        return

    print("Enter a valid choice.")
    return


def inventory_backup(array):
    backup_list = array.copy()
    print(f"New backup list: {backup_list}\n")

    return backup_list


def display_inventory(array, backup_list):
    print("===== Inventory =====")
    print(f"Main list: {array}")
    print(f"Backup list: {backup_list}")

    return


def count_product(array):
    product_name = input("Enter name of product to count: ").lower()
    
    found_product = False

    for product in array:
        if product_name == product.lower():
            found_product = True
            break
    
    if found_product:
        product_count = array.count(product_name)
        print(f"{product_name.capitalize()} quantity: {product_count}")
        return
    
    else:
        print("Product not found.")
        return
            

def import_products(array):

    while True:
        try:
            new_products = []
            product_quantity = int(input("How many products to add? : "))

            if product_quantity <= 0:
                print("Please enter a positive number.}")
                continue

            for _ in range(product_quantity):
                product_name = input("Enter product name: ")
                new_products.append(product_name)

            array.extend(new_products)
            print(f"Added {new_products} to the inventory!")
            break

        except ValueError:
            print("Enter a valid number.")
    
    return


def main() -> None:
    inventory = []
    backup = []

    while True:
        print("======= Inventory Management System =======\n")

        print("1. Add product")
        print("2. Clear inventory")
        print("3. Create inventory backup")
        print("4. Count product occurences")
        print("5. Import products")
        print("6. Search for product")
        print("7. Insert product at position")
        print("8. Remove product by position")
        print("9. Remove product by name")
        print("10. Reverse inventory")
        print("11. Sort inventory")
        print("12. Display inventory")
        print("0. Exit")
        
        print("\n")

        input_option = int(input("Select an option: "))

        if input_option == 0:
            break
        
        elif input_option == 1:
            add_product(inventory)

        elif input_option == 2:
            clear_inventory(inventory)

        elif input_option == 3:
            backup = inventory_backup(inventory)

        elif input_option == 4:
            count_product(inventory)

        elif input_option == 5:
            import_products(inventory)

        elif input_option == 12:
            display_inventory(inventory, backup)


    print("Bye")
    return

main()
