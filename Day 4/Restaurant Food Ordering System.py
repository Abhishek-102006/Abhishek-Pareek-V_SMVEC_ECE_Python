print("---Welcome to Hotel TAJ!!!---")
print("\nTODAY'S MENU\n")
print("Item     Price\n 1. Pizza     Rs250\n 2. Burger    Rs120\n 3. Sandwich    Rs100\n 4. Pasta    Rs180\n")

a = input("Enter the Dish you like to have today:")
b = int(input("Enter the quantity of dish you like to order:"))

match a:
    case "Pizza":
        print("Total Bill:", 250 * b )
    case "Burger":
        print("Total Bill:", 120 * b )
    case "Sandwich":
        print("Total Bill:", 100 * b )
    case "Pasta":
        print("Total Bill:", 180 * b )
    case _:
        print("Sorry!!! We Don't have this Menu Today")
