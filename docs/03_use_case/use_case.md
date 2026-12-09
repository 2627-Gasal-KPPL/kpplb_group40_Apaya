# Use Cases: Flashcard Apaya

![Use case diagram](use_case_diagram.png)

---

## UC1: Create Deck

- **Actor:** User
- **Requirement:** R1, R12
- **Precondition:** App is running

**Main steps:**

1. User types `deck new <name>`
2. App checks that the name is valid and not used yet
3. App creates an empty deck (0 flashcards)
4. App saves the data (UC12)
5. App shows "Deck '<name>' created"

**Wrong input:**

- Empty name: app shows "Deck name cannot be empty"
- Name already exists (not case sensitive): app shows "Deck already exists"

## UC2: View Decks and Select Active Deck

- **Actor:** User
- **Requirement:** R2
- **Precondition:** App is running

**Main steps:**

1. User types `deck list`
2. App shows all decks with number, name, and number of flashcards, and marks the active deck
3. User types `deck select <number>`
4. App sets that deck as the active deck
5. App shows "Active deck: <name>"

**Wrong input:**

- No deck yet: app shows "No decks yet. Create one with deck new <name>"
- Number not found: app shows "Deck not found"
- Not a number: app shows "Please enter a number"

## UC3: Add Flashcard

- **Actor:** User
- **Requirement:** R3, R12
- **Precondition:** An active deck is selected

**Main steps:**

1. User types `add`
2. App asks "English word:" and User types the word
3. App asks "Meaning:" and User types the meaning
4. App adds the flashcard to the active deck with mastery score 0
5. App saves the data (UC12)
6. App shows "Card <n> added to <deck>: <word> = <meaning>"

**Wrong input:**

- No active deck: app shows "Select a deck first"
- Empty word: app shows "Word cannot be empty"
- Empty meaning: app shows "Meaning cannot be empty"
- Word already in the active deck: app shows "Word already exists in this deck"

## UC4: View Flashcards

- **Actor:** User
- **Requirement:** R4
- **Precondition:** An active deck is selected

**Main steps:**

1. User types `cards`
2. App reads all flashcards in the active deck
3. App shows each flashcard with number, English word, meaning, and mastery score

**Wrong input:**

- No active deck: app shows "Select a deck first"
- Deck has no flashcards: app shows "This deck is empty"

## UC5: Edit Flashcard

- **Actor:** User
- **Requirement:** R5, R12
- **Precondition:** An active deck is selected and has at least one flashcard.

**Main steps:**

1. User types `edit <number>`
2. App shows the current word and meaning of that flashcard
3. App asks for a new word and a new meaning (empty input keeps the old value)
4. App updates the flashcard (mastery score is kept)
5. App saves the data (UC12)
6. App shows "Card <n> updated"

**Wrong input:**

- No active deck: app shows "Select a deck first"
- Number not found: app shows "Card not found"
- Not a number: app shows "Please enter a number"
- New word already used by another card: app shows "Word already exists in this deck"

## UC6: Delete Flashcard

- **Actor:** User
- **Requirement:** R6, R12
- **Precondition:** An active deck is selected and has at least one flashcard

**Main steps:**

1. User types `delete <number>`
2. App finds the flashcard in the active deck
3. App removes the flashcard (the numbers of the cards after it shift up by one)
4. App saves the data (UC12)
5. App shows "Card <n> deleted"

**Wrong input:**

- No active deck: app shows "Select a deck first"
- Number not found: app shows "Card not found"
- Not a number: app shows "Please enter a number"

## UC7: Search Flashcards

- **Actor:** User
- **Requirement:** R7
- **Precondition:** At least one deck with flashcards exists

**Main steps:**

1. User types `search <keyword>`
2. App looks for the keyword (not case sensitive) in the English word and the meaning of flashcards in the active deck
3. App shows every matching flashcard with number, word, meaning, and mastery score

**Wrong input:**

- Empty keyword: app shows "Keyword cannot be empty"
- No active deck: app shows "Select a deck first"
- No match: app shows "No flashcards found"

## UC8: Quiz a Deck

- **Actor:** User
- **Requirement:** R8
- **Precondition:** The chosen deck has at least one flashcard

**Main steps:**

1. User types `quiz` (uses the active deck) or `quiz <deck number>`
2. App asks "How many questions?" and User types a number
3. App selects the questions using mastery scores (UC11)
4. App shows the English word and User types the meaning
5. App compares the answer (not case sensitive, extra spaces ignored), shows "Correct!" or "Wrong. Answer: <meaning>", and updates the mastery score (UC10)
6. Steps 4-5 repeat for every question
7. App shows the final score

**Wrong input:**

- No deck selected or deck not found: app shows "Deck not found"
- Deck is empty: app shows "This deck is empty"
- Number of questions is not a number, zero, or negative: app shows "Please enter a number greater than 0"
- Number of questions larger than the cards available: app uses the number of cards and shows "Only <n> cards, quiz uses <n> questions"
- Empty answer: counted as wrong
- User types `quit` during the quiz: quiz stops and shows the score so far

## UC9: Random Quiz from All Decks

- **Actor:** User
- **Requirement:** R9
- **Precondition:** At least one flashcard exists in any deck

**Main steps:**

1. User types `quiz all`
2. App asks "How many questions?" and User types a number
3. App combines the flashcards of all decks and selects the questions using mastery scores (UC11)
4. App shows the English word and User types the meaning
5. App checks the answer, shows the result, and updates the mastery score in the card's own deck (UC10)
6. Steps 4-5 repeat for every question
7. App shows the final score

**Wrong input:**

- All decks are empty or no deck exists: app shows "No flashcards available"
- Number of questions is not a number, zero, or negative: app shows "Please enter a number greater than 0"
- Number of questions larger than the cards available: app uses the number of cards available
- User types `quit` during the quiz: quiz stops and shows the score so far

## UC10: Update Mastery Score

- **Actor:** User 
- **Requirement:** R10, R12
- **Precondition:** A quiz question has just been answered

**Main steps:**

1. App checks whether the answer is correct
2. If correct, the mastery score goes up by 1 (maximum 10)
3. If wrong, the mastery score goes down by 1 (minimum 0)
4. App saves the new score (UC12)

**Wrong input:**

- Empty answer: counted as wrong, score goes down
- Score already at the minimum or maximum: score stays the same

## UC11: Select Quiz Cards by Mastery

- **Actor:** User 
- **Requirement:** R11
- **Precondition:** A quiz is starting

**Main steps:**

1. App gives every flashcard a weight, for example weight = 6 - mastery score
2. App picks flashcards randomly, where a higher weight means a higher chance
3. App does not pick the same flashcard twice in one quiz
4. App gives the selected list of questions to the quiz

**Wrong input:**

- Flashcards with the same score: all have the same chance
- Fewer cards than questions: all cards are used once

## UC12: Save and Load Data

- **Actor:** User
- **Requirement:** R12
- **Precondition:** None

**Main steps (load):**

1. User starts the app
2. App reads `flashcards.json`
3. App loads all decks, flashcards, and mastery scores

**Main steps (save):**

1. User changes data (UC1, UC3, UC5, UC6, or UC10)
2. App writes all decks, flashcards, and mastery scores to `flashcards.json`

**Wrong input:**

- `flashcards.json` does not exist (first run): app starts with empty data and creates the file on the first save
- File is empty or broken JSON: app shows "Data file is corrupted. Starting with empty data" and does not crash
- File cannot be written: app shows "Could not save data"

---
