import json
import os
import random

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flashcards.json')
MIN_SCORE = 0
MAX_SCORE = 10


def normalize(text: str) -> str:
    return " ".join(text.split()).lower()


def _is_valid_data(data) -> bool:
    if not isinstance(data, dict) or not isinstance(data.get("decks"), list):
        return False
    for deck in data["decks"]:
        if not isinstance(deck, dict) or not isinstance(deck.get("name"), str):
            return False
        if not isinstance(deck.get("cards"), list):
            return False
        for card in deck["cards"]:
            if not isinstance(card, dict):
                return False
            if not isinstance(card.get("word"), str):
                return False
            if not isinstance(card.get("meanings"), list):
                return False
            score = card.get("mastery_score")
            if isinstance(score, bool) or not isinstance(score, int):
                return False
    return True


def load_data(filepath: str = DATA_FILE) -> dict:
    if not os.path.isfile(filepath):
        return {"decks": []}
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError):
        print("Data file is corrupted. Starting with empty data")
        return {"decks": []}

    if not _is_valid_data(data):
        print("Data file is corrupted. Starting with empty data")
        return {"decks": []}
    return data


def save_data(filepath: str = DATA_FILE, decks: dict | None = None) -> bool:
    if decks is None:
        decks = {"decks": []}

    try:
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(decks, file, indent=2, ensure_ascii=False)
        return True
    except OSError:
        print("Could not save data")
        return False


def parse_meanings(raw_text: str) -> list[str]:
    meanings: list[str] = []
    seen: set[str] = set()

    for part in raw_text.split(";"):
        cleaned = " ".join(part.split())
        if cleaned and cleaned.lower() not in seen:
            seen.add(cleaned.lower())
            meanings.append(cleaned)

    return meanings


def create_deck(data: dict, name: str) -> None:
    clean_name = name.strip()
    if not clean_name:
        print("Deck name cannot be empty")
        return

    for deck in data["decks"]:
        if deck["name"].lower() == clean_name.lower():
            print("Deck already exists")
            return

    data["decks"].append({"name": clean_name, "cards": []})
    save_data(DATA_FILE, data)
    print(f"Deck '{clean_name}' created")


def list_decks(data: dict, active_index: int | None) -> None:
    decks = data["decks"]
    if not decks:
        print("No decks yet. Create one with deck new <name>")
        return

    for i, deck in enumerate(decks, start=1):
        count = len(deck["cards"])
        unit = "card" if count == 1 else "cards"
        active_mark = " [ACTIVE]" if active_index == i - 1 else ""
        print(f"{i}. {deck['name']} ({count} {unit}){active_mark}")


def select_deck(data: dict, number_str: str) -> int | None:
    decks = data["decks"]
    if not decks:
        print("No decks yet. Create one with deck new <name>")
        return None

    clean_num = number_str.strip()
    if not clean_num.isdigit():
        print("Please enter a number")
        return None

    index = int(clean_num) - 1
    if not (0 <= index < len(decks)):
        print("Deck not found")
        return None

    return index


def has_active_deck(data: dict, active_index: int | None) -> bool:
    if active_index is None or not (0 <= active_index < len(data["decks"])):
        print("Select a deck first")
        return False
    return True


def format_card(number: int, card: dict) -> str:
    meanings_str = "; ".join(card["meanings"])
    return f"{number}. {card['word']} - {meanings_str} (Mastery: {card['mastery_score']})"


def add_card(data: dict, active_index: int | None) -> None:
    if not has_active_deck(data, active_index):
        return
    deck = data["decks"][active_index]

    try:
        word = " ".join(input("English word: ").split())
        if not word:
            print("Word cannot be empty")
            return

        meanings = parse_meanings(input("Meaning (separate with ;): "))
    except (KeyboardInterrupt, EOFError):
        print()
        return

    if not meanings:
        print("Meaning cannot be empty")
        return

    if any(card["word"].lower() == word.lower() for card in deck["cards"]):
        print("Word already exists in this deck")
        return

    deck["cards"].append({"word": word, "meanings": meanings, "mastery_score": 0})
    save_data(DATA_FILE, data)
    print(f"Card {len(deck['cards'])} added to {deck['name']}: {word} = {'; '.join(meanings)}")


def list_cards(data: dict, active_index: int | None) -> None:
    if not has_active_deck(data, active_index):
        return

    cards = data["decks"][active_index]["cards"]
    if not cards:
        print("This deck is empty")
        return

    for i, card in enumerate(cards, start=1):
        print(format_card(i, card))


def edit_card(data: dict, active_index: int | None, number_str: str) -> None:
    if not has_active_deck(data, active_index):
        return

    clean_num = number_str.strip()
    if not clean_num.isdigit():
        print("Please enter a number")
        return

    cards = data["decks"][active_index]["cards"]
    index = int(clean_num) - 1
    if not (0 <= index < len(cards)):
        print("Card not found")
        return

    card = cards[index]
    print(f"Current: {card['word']} = {'; '.join(card['meanings'])}")

    try:
        raw_word = input("New word (leave empty to keep): ")
        raw_meanings = input("New meaning (separate with ;, leave empty to keep): ")
    except (KeyboardInterrupt, EOFError):
        print()
        return

    new_word = " ".join(raw_word.split())
    if new_word and normalize(new_word) != normalize(card["word"]):
        if any(normalize(c["word"]) == normalize(new_word) for i, c in enumerate(cards) if i != index):
            print("Word already exists in this deck")
            return

    if raw_meanings.strip():
        parsed_meanings = parse_meanings(raw_meanings)
        if not parsed_meanings:
            print("Meaning cannot be empty")
            return
        card["meanings"] = parsed_meanings

    if new_word:
        card["word"] = new_word

    save_data(DATA_FILE, data)
    print(f"Card {index + 1} updated")


def delete_card(data: dict, active_index: int | None, number_str: str) -> None:
    if not has_active_deck(data, active_index):
        return

    clean_num = number_str.strip()
    if not clean_num.isdigit():
        print("Please enter a number")
        return

    cards = data["decks"][active_index]["cards"]
    index = int(clean_num) - 1
    if not (0 <= index < len(cards)):
        print("Card not found")
        return

    cards.pop(index)
    save_data(DATA_FILE, data)
    print(f"Card {index + 1} deleted")


def search_cards(data: dict, active_index: int | None, keyword: str) -> None:
    clean_keyword = keyword.strip().lower()
    if not clean_keyword:
        print("Keyword cannot be empty")
        return
    if not has_active_deck(data, active_index):
        return

    found_cards = []
    for i, card in enumerate(data["decks"][active_index]["cards"], start=1):
        word_match = clean_keyword in card["word"].lower()
        meanings_match = any(clean_keyword in m.lower() for m in card["meanings"])
        if word_match or meanings_match:
            found_cards.append((i, card))

    if not found_cards:
        print("No flashcards found")
        return

    for i, card in found_cards:
        print(format_card(i, card))


def update_mastery(card: dict, is_correct: bool) -> None:
    if is_correct:
        card["mastery_score"] = min(MAX_SCORE, card["mastery_score"] + 1)
    else:
        card["mastery_score"] = max(MIN_SCORE, card["mastery_score"] - 1)


def pick_weighted_cards(cards: list[dict], count: int) -> list[dict]:
    pool = list(cards)
    selected: list[dict] = []
    target = min(count, len(pool))

    for _ in range(target):
        weights = [max(1, (MAX_SCORE + 1) - c["mastery_score"]) for c in pool]
        chosen_idx = random.choices(range(len(pool)), weights=weights, k=1)[0]
        selected.append(pool.pop(chosen_idx))

    return selected


def prompt_add_meaning(card: dict, guess: str, filepath: str, data: dict) -> None:
    clean_guess = " ".join(guess.split())
    if not clean_guess:
        return

    if any(normalize(m) == normalize(clean_guess) for m in card["meanings"]):
        return

    try:
        choice = input(f"Add '{clean_guess}' as a new meaning? (y/n): ").strip().lower()
    except (KeyboardInterrupt, EOFError):
        print()
        return

    if choice == "y":
        card["meanings"].append(clean_guess)
        save_data(filepath, data)
        print(f"Added '{clean_guess}' as a new meaning")


def _run_quiz_session(data: dict, cards: list[dict]) -> None:
    try:
        qty_str = input("How many questions? ").strip()
    except (KeyboardInterrupt, EOFError):
        print()
        return

    if not qty_str.isdigit() or int(qty_str) <= 0:
        print("Please enter a number greater than 0")
        return

    num_questions = int(qty_str)
    if num_questions > len(cards):
        num_questions = len(cards)
        print(f"Only {num_questions} cards, quiz uses {num_questions} questions")

    quiz_cards = pick_weighted_cards(cards, num_questions)
    score = 0
    answered = 0

    for i, card in enumerate(quiz_cards, start=1):
        print(f"\n[{i}/{num_questions}] Word: {card['word']}")
        try:
            raw_answer = input("Meaning (or 'quit' to stop): ")
        except (KeyboardInterrupt, EOFError):
            print()
            break

        if normalize(raw_answer) == "quit":
            break

        answered += 1
        norm_answer = normalize(raw_answer)
        accepted_meanings = [normalize(m) for m in card["meanings"]]

        if norm_answer and norm_answer in accepted_meanings:
            print("Correct!")
            score += 1
            update_mastery(card, True)
            save_data(DATA_FILE, data)
        else:
            print(f"Wrong. Accepted meanings: {'; '.join(card['meanings'])}")
            update_mastery(card, False)
            save_data(DATA_FILE, data)
            if norm_answer:
                prompt_add_meaning(card, raw_answer, DATA_FILE, data)

    print(f"\nQuiz finished! Score: {score}/{answered}")


def run_all_quiz(data: dict) -> None:
    all_cards = [card for deck in data["decks"] for card in deck["cards"]]
    if not all_cards:
        print("No flashcards available")
        return

    _run_quiz_session(data, all_cards)

def run_deck_quiz(data: dict, deck_index: int) -> None:
    cards = data["decks"][deck_index]["cards"]
    if not cards:
        print("This deck is empty")
        return

    _run_quiz_session(data, cards)

def main() -> None:
    data = load_data(DATA_FILE)
    active_index: int | None = None

    print("Welcome to Flashcard Apaya! Type 'exit' to quit")

    while True:
        try:
            line = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break

        if not line:
            continue

        parts = line.split(maxsplit=1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        if cmd == "exit":
            print("Bye!")
            break

        elif cmd == "deck":
            sub_parts = arg.split(maxsplit=1)
            subcmd = sub_parts[0].lower() if sub_parts else ""
            sub_arg = sub_parts[1] if len(sub_parts) > 1 else ""
            if subcmd == "new":
                create_deck(data, sub_arg)
            elif subcmd == "list":
                list_decks(data, active_index)
            elif subcmd == "select":
                new_index = select_deck(data, sub_arg)
                if new_index is not None:
                    active_index = new_index
                    print(f"Active deck: {data['decks'][active_index]['name']}")
            else:
                print("Unknown deck command. Use: deck new <name>, deck list, or deck select <number>")

        elif cmd == "add":
            add_card(data, active_index)

        elif cmd == "cards":
            list_cards(data, active_index)

        elif cmd == "edit":
            edit_card(data, active_index, arg)

        elif cmd == "delete":
            delete_card(data, active_index, arg)

        elif cmd == "search":
            search_cards(data, active_index, arg)

        elif cmd == "quiz":
            clean_arg = arg.strip()
            if clean_arg.lower() == "all":
                run_all_quiz(data)
            elif clean_arg == "":
                if has_active_deck(data, active_index):
                    run_deck_quiz(data, active_index)
            else:
                deck_index = select_deck(data, clean_arg)
                if deck_index is not None:
                    run_deck_quiz(data, deck_index)

        else:
            print("Unknown command")


if __name__ == "__main__":
    main()