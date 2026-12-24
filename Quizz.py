from Cards import cards_generator
from json_handler import save_json


def quiz_start(difficulty, nb_questions):
    score = 0
    deck, data = cards_generator(difficulty, nb_questions)

    for card in deck:
        answer = input(f"What does {card['Kanji']} ({card['Hiragana']}) mean? ")
        card_cleaning = card["Traduction"].strip().lower()
        answer_cleaning = answer.strip().lower()

        if answer_cleaning == card_cleaning:
            print("Very good!")
            score += 1
        else:
            card["Error"] += 1
            print(f"Failed, it was: {card['Traduction']}")

    save_json(data)

    print(f"Final score: {score}/{len(deck)}")
