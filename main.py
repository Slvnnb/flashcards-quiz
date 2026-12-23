from Quizz import quiz_start
from Cards import add_flashcards


while True:

    print("========== Japanese Flashcards Quiz ==========")
    print("1) Review your current cards")
    print("2) Add new cards")
    print("3) Quit")

    choice = int(input("What do you want to do ?  "))

    if choice == 1:
        nb_questions = int(input("How many cards do you want to review ? "))
        quiz_start(nb_questions)
    if choice == 2:
        add_flashcards()
    if choice == 3:
        print("See you soon !!")
        break
    else:
        print("Please choose 1, 2 or 3")


