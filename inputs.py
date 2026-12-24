def ask_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("That's not a number !")