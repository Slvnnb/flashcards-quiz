from Quizz import quiz_start
from Cards import add_flashcards
from json_handler import load_json
from inputs import ask_number, ask_difficulty, has_cards

while True:
    print("========== Japanese Flashcards Quiz ==========")
    print("1) Review your current cards")
    print("2) Add new cards")
    print("3) Quit")

    choice = ask_number("What do you want to do ? ")
 
    if choice == 1:
        data = load_json()
        difficulty = ask_difficulty("Which difficulty do you want to review: ")
        proof = has_cards(difficulty, data)
        if proof == False:
            answer = input("Do you want to add some cards: yes or no ? ").strip().lower()
            if answer == "yes":
                add_flashcards(difficulty)
            elif answer == "no":
                continue
        nb_questions = ask_number("How many cards do you want to review ? ") 
        quiz_start(difficulty, nb_questions)

    elif choice == 2:
        difficulty = ask_difficulty("Which difficulty: ")
        add_flashcards(difficulty)

    elif choice == 3:
        print("See you soon !!")
        break

    else:
        print("Please choose 1, 2 or 3")