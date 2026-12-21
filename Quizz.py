from Cards import cards_generator

nb_questions = 5
score = 0 
deck = cards_generator(nb_questions)
for card in deck:
    answer = input(f"What it means : {card['Kanji']}, ({card['Hiragana']}) ? ")
    card_cleaning = card["Traduction"].strip().lower()
    answer_cleaning = answer.strip().lower()

    if answer_cleaning == card_cleaning:
        print("Very good !")
        score += 1
    else:
        print(f"Failed, it was : {card['Traduction']}")
print(f"Final score : {score}/{nb_questions}")
