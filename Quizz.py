import json
from Cards import cards_generator



def quiz_start(nb_questions):
    
    score = 0 
    deck, data = cards_generator(nb_questions)

    for card in deck:
        answer = input(f"What it means : {card['Kanji']}, ({card['Hiragana']}) ? ")
        card_cleaning = card["Traduction"].strip().lower()
        answer_cleaning = answer.strip().lower()
        if answer_cleaning == card_cleaning:
            print("Very good !")
            score += 1
        else:
            card["Error"] += 1
            print(f"Failed, it was : {card['Traduction']}")

    with open("japanese_words.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Final score : {score}/{nb_questions}")
