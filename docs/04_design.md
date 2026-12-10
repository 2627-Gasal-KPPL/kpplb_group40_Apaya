# Design: Flashcard Apaya

## Commands

| Command | What it does | Example | 
| ----- | ----- | ----- | 
| `deck new <name>` | Create a new empty flashcard deck | `deck new TOEFL` | 
| `deck list` | Show all decks and mark the active deck | `deck list` | 
| `deck select <number>` | Set a deck as the active deck by its number | `deck select 1` | 
| `add` | Add a flashcard with `;`-separated Indonesian meanings to the active deck | `add` | 
| `cards` | View all flashcards, Indonesian meanings, and mastery scores in the active deck | `cards` | 
| `edit <number>` | Edit a flashcard's word or `;`-separated meanings in the active deck | `edit 2` | 
| `delete <number>` | Delete a flashcard from the active deck | `delete 1` | 
| `search <keyword>` | Search flashcards by word or any meaning in the active deck | `search sementara` | 
| `quiz` | Start a weighted random quiz using the active deck | `quiz` | 
| `quiz <deck number>` | Start a weighted random quiz using a specific deck | `quiz 1` | 
| `quiz all` | Start a weighted random quiz combining all decks | `quiz all` | 
| `help` | Display all available commands | `help` | 
| `exit` | Close the application | `exit` | 

## Data Storage

All decks, flashcards, and mastery scores are saved in `flashcards.json`. Each card stores its English `word`, a list of Indonesian `meanings`, and an integer `mastery_score` (`0` to `10`). Multiple Indonesian meanings are entered and displayed in the CLI separated by `;` (e.g., `sementara; singkat`).

```json
{
  "decks": [
    {
      "name": "TOEFL",
      "cards": [
        {
          "word": "ephemeral",
          "meanings": ["sementara", "singkat", "tidak kekal"],
          "mastery_score": 2
        },
        {
          "word": "ubiquitous",
          "meanings": ["ada di mana-mana", "tersebar luas"],
          "mastery_score": 0
        }
      ]
    }
  ]
}
```

## Quiz, Answer Matching, and Mastery Rules

* **Initial score (`UC3`):** Every newly added flashcard starts with `mastery_score = 0`.
* **Multi-meaning matching (`UC8`, `UC9`):** User input is trimmed and compared case-insensitively against every item in `card["meanings"]`. Matching any one stored meaning counts as correct.
* **Quick meaning addition on wrong guess (`UC5`, `UC8`, `UC9`):** When a non-empty answer does not match any stored meaning, the app shows all accepted meanings (`Wrong. Accepted meanings: ...`), updates the mastery score, and prompts `Add '<user_answer>' as a new meaning? (y/n):`. Entering `y` appends the answer to `card["meanings"]` (without duplicates) and saves `flashcards.json` (`UC12`).
* **Score update (`UC10`):** A correct answer increases `mastery_score` by `1` (maximum `10`). A wrong or empty answer decreases `mastery_score` by `1` (minimum `0`).
* **Card selection weight (`UC11`):** Each card is assigned `weight = 11 - mastery_score` (ranging from `11` for score `0` down to `1` for score `10`), giving lower-mastery cards a higher probability of appearing without repeating a card in the same quiz.

## Code Structure
| Function | Job | Req |
|------------------------|--------------------------------------------------------------------------|-----------|
| `parse_meanings()` | Parse `;`-separated string into a list of unique Indonesian meanings | R3, R5 |
| `create_deck()` | Create a new deck if name is valid and unique | R1 |
| `list_decks()` | Show all decks and highlight the active deck | R2 |
| `select_deck()` | Validate deck number and set the active deck | R2 |
| `add_card()` | Prompt for English word & Indonesian meanings and add card | R3 |
| `list_cards()` | Display all flashcards, meanings, and scores in the active deck | R4 |
| `edit_card()` | Edit a flashcard's word and/or `;`-separated Indonesian meanings | R5 |
| `prompt_add_meaning()` | Prompt user to append their wrong guess as a new Indonesian meaning | R5, R8, R9, R12 |
| `delete_card()` | Delete a flashcard from the active deck | R6 |
| `search_cards()` | Search flashcards by keyword in word or meanings | R7 |
| `run_deck_quiz()` | Run a quiz session on a single deck | R8 |
| `run_all_quiz()` | Run a quiz session across all decks | R9 |
| `update_mastery()` | Update card mastery score (`+1` or `-1` within `0..10`) | R10 |
| `pick_weighted_cards()` | Pick unique quiz cards weighted by mastery score | R11 |
| `load_data()` | Load decks and flashcards from `flashcards.json` | R12 |
| `save_data()` | Save decks and flashcards to `flashcards.json` | R12 |
| `main()` | Run the main CLI loop and parse user commands | R1-R12 |