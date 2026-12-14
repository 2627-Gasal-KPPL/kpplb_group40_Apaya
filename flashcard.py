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

        elif cmd == "search":
            search_cards(data, active_index, arg)
    
        else:
            print("Unknown command")


if __name__ == "__main__":
    main()