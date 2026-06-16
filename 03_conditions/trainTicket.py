seat_type = input("Enter you seat type (sleeper/AC/general/luxury): ").lower()

match seat_type:
    case "sleeper":
        print("Your ticket is in sleeper cell")
    case "ac":
        print("Your ticket is in AC cell")
    case "general":
        print("Your ticket is in general cell")
    case "luxury":
        print("Your ticket is in luxury cell")
    case _:
        print("Invalid seat type")