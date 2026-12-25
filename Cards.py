import random
from json_handler import load_json, save_json
from inputs import ask_number


def cards_generator(difficulty, nb_questions):
    data = load_json()
    words = data["Japanese_Words"][difficulty]
    deck = list(words.keys())
    nb_questions = min(nb_questions, len(deck))

    weights = []
    for key in deck:
        weights.append(words[key]["Error"] + 1)

    result = []
    for i in range(nb_questions):
        card = random.choices(deck, weights=weights, k=1)[0]
        pos = deck.index(card)
        deck.pop(pos)
        weights.pop(pos)
        result.append(words[card])

    return result, data


def add_flashcards():
    data = load_json()
    nb_new_cards = ask_number("How many cards do you want to add ? ")
    
    for i in range(nb_new_cards):
        print(f"===== Card number {i + 1} =====")
        
        difficulty = input("What is the difficulty ? ").strip().upper()

        if difficulty not in data["Japanese_Words"]:
            data["Japanese_Words"][difficulty] = {}

        kanji = input("Kanji: ").strip()
        hiragana = input("Hiragana: ").strip()
        traduction = input("Translation: ").strip()
        meaning = input("Meaning: ").strip()
        card_name = traduction.lower()

        data["Japanese_Words"][difficulty][card_name] = {
            "Kanji": kanji,
            "Hiragana": hiragana,
            "Traduction": traduction,
            "Sens": meaning,
            "Error": 0,
        }

        save_json(data)



        

        
        


