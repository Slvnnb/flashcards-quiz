LEVELS = ["N1", "N2", "N3", "N4", "N5"] 


def ask_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("That's not a number !")


def ask_difficulty(message):
    while True:
        print(LEVELS)
        difficulty = input(message).strip().upper()

        if difficulty not in LEVELS:
            print("This difficulty doesn't exist !")

        else:
            return difficulty

def has_cards(difficulty, json_data):

    if difficulty not in json_data["Japanese_Words"] or len(json_data["Japanese_Words"][difficulty]) == 0:
        print(f"There are no {difficulty} cards yet.")
        return False
    else:
        return True
