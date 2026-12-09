print("Welecome to Hospital!!!")

print("\n Patient Condition \n 1. Critical\n 2. High Priority\n 3. Normal\n 4. General\n")
P riority = input("Enter the Patient Condition:")

match Priority:
    case "Critical":
        print("Emergency!!! Code RED. Patient is Admitted to ICU")
    case "High priority":
        print("Emergency!!! Code YELLOW. Patient is given a Priority")
    case "Normal":
        print("Code GREEN. Patient is OP")
    case "General":
        print("Code GREEN. General Check up")
    case _:
        print("No Valid Condition is Found")
