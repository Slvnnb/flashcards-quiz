from Quizz import quiz_start
from Cards import add_flashcards
from json_handler import load_json
from inputs import ask_number

while True:
    print("========== Japanese Flashcards Quiz ==========")
    print("1) Review your current cards")
    print("2) Add new cards")
    print("3) Quit")

    choice = ask_number("What do you want to do ? ")
 
    if choice == 1:
        data = load_json()
        print(list(data["Japanese_Words"].keys()))
        difficulty = input("Which difficulty do you want to review: ").strip().upper()
        nb_questions = ask_number("How many cards do you want to review ? ") 
        quiz_start(difficulty, nb_questions)

    elif choice == 2:
        add_flashcards()

    elif choice == 3:
        print("See you soon !!")
        break

    else:
        print("Please choose 1, 2 or 3")