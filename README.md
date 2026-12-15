# Flashcard Apaya

A command-line flashcard application to help students organize and memorize English vocabulary through interactive quizzes

## Project Presentation

| Format     | File                                        |
| ---------- | ------------------------------------------- |
| PDF        | [View Presentation (PDF)](docs/slide.pdf)   |
| PowerPoint | [View Presentation (PPTX)](docs/slide.pptx) |

## Main Features

| Feature                | Description                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------- |
| Deck Management        | Create and organize vocabulary decks based on topics or learning goals                        |
| Flashcard Management   | Add, view, edit, and delete flashcards containing English words and their Indonesian meanings |
| Multiple Meanings      | Store multiple Indonesian meanings for a single English word                                  |
| Search Flashcards      | Find flashcards using keywords from English words or Indonesian meanings                      |
| Interactive Quiz       | Practice vocabulary through quizzes from a selected deck or all available decks               |
| Adaptive Quiz          | Prioritize flashcards with lower mastery scores using weighted random selection               |
| Mastery Tracking       | Automatically update mastery scores based on correct and incorrect answers                    |
| Quick Meaning Addition | Add a new accepted meaning directly when answering a quiz incorrectly                         |
| Data Persistence       | Automatically save and load decks, flashcards, and mastery scores using JSON storage          |

## Commands

| Command                | Description                                             |
| ---------------------- | ------------------------------------------------------- |
| `deck new <name>`      | Create a new empty flashcard deck                       |
| `deck list`            | Display all decks and highlight the active deck         |
| `deck select <number>` | Select a deck as the active deck                        |
| `add`                  | Add a new flashcard to the active deck                  |
| `cards`                | Display all flashcards, meanings, and mastery scores    |
| `edit <number>`        | Edit an existing flashcard's word or meanings           |
| `delete <number>`      | Delete a flashcard from the active deck                 |
| `search <keyword>`     | Search flashcards by English word or Indonesian meaning |
| `quiz`                 | Start a quiz using the active deck                      |
| `quiz <deck number>`   | Start a quiz using a specific deck                      |
| `quiz all`             | Start a random quiz combining flashcards from all decks |
| `exit`                 | Close the application                                   |

## Quiz & Mastery System

| Rule            | Description                                                                            |
| --------------- | -------------------------------------------------------------------------------------- |
| Initial Mastery | Every newly created flashcard starts with a mastery score of `0`                       |
| Correct Answer  | Increases the mastery score by `1`, up to a maximum of `10`                            |
| Wrong Answer    | Decreases the mastery score by `1`, down to a minimum of `0`                           |
| Answer Matching | Answers are case-insensitive and can match any of the stored meanings                  |
| Add New Meaning | Users can add an incorrect guess as a new accepted meaning by answering `y`            |
| Weighted Random | Flashcards with lower mastery scores have a higher probability of appearing in quizzes |
| No Repetition   | A flashcard will not appear more than once in the same quiz session                    |

## Getting Started

### Prerequisites

| Requirement      | Description                                            |
| ---------------- | ------------------------------------------------------ |
| Python           | Python 3.10 or newer                                   |
| Terminal         | Any terminal that supports running Python applications |
| Operating System | Windows, Linux, or macOS                               |

### Installation & Execution

| Step | Command                      | Description                       |
| ---- | ---------------------------- | --------------------------------- |
| 1    | `git clone <repository-url>` | Clone this repository             |
| 2    | `cd kpplb_group40_Apaya`     | Navigate to the project directory |
| 3    | `python src/flashcard.py`    | Start the application             |

### Example

```bash
python src/flashcard.py
```

Once the application starts, the welcome message will appear:

```text
Welcome to Flashcard Apaya! Type 'exit' to quit
>
```

You can now start creating decks and managing your flashcards directly from the terminal

## Data Storage

| Property    | Description                                                                                  |
| ----------- | -------------------------------------------------------------------------------------------- |
| File        | `src/flashcards.json`                                                                        |
| Format      | JSON                                                                                         |
| Stored Data | Deck names, English words, Indonesian meanings, and mastery scores                           |
| Persistence | Data is automatically loaded when the application starts and saved whenever changes are made |

Example JSON structure:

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

## Project Documentation

| File                                                                        | Description                                                                     |
| --------------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| [`01_plan.md`](docs/01_plan.md)                                             | Project planning, problem identification, SDLC method, team tasks, and schedule |
| [`02_requirements.md`](docs/02_requirements.md)                             | Functional requirements of the application                                      |
| [`03_use_case/use_case.md`](docs/03_use_case/use_case.md)                   | Use case descriptions and application interactions                              |
| [`03_use_case/use_case_diagram.png`](docs/03_use_case/use_case_diagram.png) | Visual representation of the application's use cases                            |
| [`04_design.md`](docs/04_design.md)                                         | Application commands, data structure, quiz logic, and code design               |
| [`05_testing.md`](docs/05_testing.md)                                       | Test cases, results, and bug fixes                                              |
| [`slide.pdf`](docs/slide.pdf)                                               | Project presentation in PDF format                                              |
| [`slide.pptx`](docs/slide.pptx)                                             | Editable project presentation.                                                  |

## Team

| Member              | NRP        |
| ------------------- | ---------- |
| Moh Zidan Ilmi Alwi | 5025251116 |
| Naufal Syahputra    | 5025251075 |

---

**Flashcard Apaya — Learn, Practice, and Master Your Vocabulary!**
