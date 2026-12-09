print("Welecome to Instagram!!!")
screen = input("Enter Screen name:")

match screen:
    case "home":
        print("Opening home screen")
    case "search":
        print("Opening Search bar")
    case "Reels":
        print("Opening Reels")
    case "Profile":
        print("Opening Profile screen")
    case _:
        print("Screen Not Found")

        
