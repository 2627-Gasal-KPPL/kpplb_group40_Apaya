# Testing: Flashcard Apaya

## Test Cases (Run 1)

| ID  | Req    | Input                                                                 | Expected                                             | Actual                                                           | Result |
| --- | ------ | --------------------------------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------------------- | ------ |
| T1  | R1     | `deck new TOEFL`                                                      | Deck 'TOEFL' created                                 | Deck 'TOEFL' created                                             | Pass   |
| T2  | R1     | `deck new toefl` (same name, different case)                          | Deck already exists                                  | Deck already exists                                              | Pass   |
| T3  | R1     | `deck new` (empty name)                                               | Deck name cannot be empty                            | Deck name cannot be empty                                        | Pass   |
| T4  | R2     | `deck list` (no decks yet)                                            | No decks yet. Create one with deck new <name>        | Same message                                                     | Pass   |
| T5  | R2     | `deck select 1`, then `deck list`                                     | Active deck: TOEFL, deck 1 marked [ACTIVE]           | Active deck: TOEFL, deck 1 marked [ACTIVE]                       | Pass   |
| T6  | R2     | `deck select 5` (not exist)                                           | Deck not found                                       | Deck not found                                                   | Pass   |
| T7  | R2     | `deck select abc`                                                     | Please enter a number                                | Please enter a number                                            | Pass   |
| T8  | R3     | `add`, word `fleeting`, meaning `sementara; cepat berlalu; SEMENTARA` | Card added with 2 unique meanings, mastery_score 0   | Card 1 added: fleeting = sementara; cepat berlalu, mastery 0     | Pass   |
| T9  | R3     | `add`, word `FLEETING` (already in deck)                              | Word already exists in this deck                     | Word already exists in this deck                                 | Pass   |
| T10 | R3     | `add`, word `clear`, meaning empty                                    | Meaning cannot be empty                              | Meaning cannot be empty                                          | Pass   |
| T11 | R3     | `add`, word empty                                                     | Word cannot be empty                                 | Word cannot be empty                                             | Pass   |
| T12 | R3     | `add` before selecting a deck                                         | Select a deck first                                  | Select a deck first                                              | Pass   |
| T13 | R4     | `cards`                                                               | Each card shown as number, word, meanings, mastery   | `1. fleeting - sementara; cepat berlalu (Mastery: 0)`            | Pass   |
| T14 | R4     | `cards` on an empty deck                                              | This deck is empty                                   | This deck is empty                                               | Pass   |
| T15 | R4     | `cards` before selecting a deck                                       | Select a deck first                                  | Select a deck first                                              | Pass   |
| T16 | R5     | `edit 1`, new word `fleeting2`, new meaning `sementara; singkat`      | Word and meanings changed and saved                  | Card 1 updated, data changed                                     | Pass   |
| T17 | R5     | `edit 1`, press Enter twice (keep both)                               | Card stays the same                                  | Card unchanged, but app still prints "Card 1 updated"            | Pass   |
| T18 | R5     | `edit 1`, new word `B2` (card 2 is already `b2`)                      | Word already exists in this deck                     | Word already exists in this deck                                 | Pass   |
| T19 | R5     | `edit abc`                                                            | Please enter a number                                | Please enter a number                                            | Pass   |
| T20 | R5     | `edit 9`                                                              | Card not found                                       | Card not found                                                   | Pass   |
| T21 | R6     | `delete 1`                                                            | Card 1 deleted and saved                             | Card 1 deleted                                                   | Pass   |
| T22 | R6     | `delete 9`                                                            | Card not found                                       | Card not found                                                   | Pass   |
| T23 | R6     | `delete x`                                                            | Please enter a number                                | Please enter a number                                            | Pass   |
| T24 | R7     | `search SEMENTARA` (match in meaning, other case)                     | Matching card shown                                  | Card with `sementara` shown                                      | Pass   |
| T25 | R7     | `search` (empty keyword)                                              | Keyword cannot be empty                              | Keyword cannot be empty                                          | Pass   |
| T26 | R7     | `search zzz`                                                          | No flashcards found                                  | No flashcards found                                              | Pass   |
| T27 | R8     | `deck select 1`, then `quiz`                                          | Quiz on the active deck starts (How many questions?) | Nothing printed, no quiz                                         | Fail   |
| T28 | R8     | `quiz 1`                                                              | Quiz on deck 1 starts                                | Nothing printed, no quiz                                         | Fail   |
| T29 | R8     | `quiz 9` (deck not exist)                                             | Deck not found                                       | Nothing printed                                                  | Fail   |
| T30 | R8     | `quiz abc`                                                            | Please enter a number                                | Nothing printed                                                  | Fail   |
| T31 | R8     | `quiz` before selecting a deck                                        | Select a deck first                                  | Nothing printed                                                  | Fail   |
| T32 | R8     | `quiz 3` (deck 3 has no cards)                                        | This deck is empty                                   | Nothing printed                                                  | Fail   |
| T33 | R9     | `quiz all` when no cards exist                                        | No flashcards available                              | No flashcards available                                          | Pass   |
| T34 | R9     | `quiz all`, `1`, answer ` SEMENTARA`                                  | Correct! (trim, ignore case), Score 1/1              | Correct!, Score 1/1                                              | Pass   |
| T35 | R9     | `quiz all`, `1`, answer `Cepat   Berlalu` (2nd meaning)               | Correct!                                             | Correct!                                                         | Pass   |
| T36 | R9     | `quiz all`, `99` (only 1 card exists)                                 | Limited to number of cards, info shown               | "Only 1 cards, quiz uses 1 questions", quiz runs with 1 question | Pass   |
| T37 | R9     | `quiz all`, then `0` and `abc`                                        | Please enter a number greater than 0                 | Same message for both                                            | Pass   |
| T38 | R9     | `quiz all`, `1`, answer `quit`                                        | Quiz stops, mastery unchanged                        | Score 0/0, mastery still 3                                       | Pass   |
| T39 | R5     | Wrong answer `singkat`, then `y`                                      | Accepted meanings shown, `singkat` added and saved   | Meanings shown, `singkat` added in flashcards.json               | Pass   |
| T40 | R5     | Wrong answer `singkat`, then `n`                                      | Meaning not added                                    | Meaning not added                                                | Pass   |
| T41 | R10    | Correct answer on card with mastery 5                                 | Mastery becomes 6                                    | 6                                                                | Pass   |
| T42 | R10    | Wrong answer on card with mastery 5                                   | Mastery becomes 4                                    | 4                                                                | Pass   |
| T43 | R10    | Empty answer on card with mastery 5                                   | Mastery 4, no "add meaning" question                 | 4, no question                                                   | Pass   |
| T44 | R10    | Correct answer on card with mastery 10                                | Stays 10                                             | 10                                                               | Pass   |
| T45 | R10    | Wrong answer on card with mastery 0                                   | Stays 0                                              | 0                                                                | Pass   |
| T46 | R11    | Pick 1 card from {mastery 0, mastery 10}, 4000 times                  | About 11 : 1 (weights 11 and 1)                      | 3652 : 348 (about 10.5 : 1)                                      | Pass   |
| T47 | R11    | Pick 5 of 5 cards, 200 quizzes                                        | No card repeated in one quiz                         | No repeat in all 200 quizzes                                     | Pass   |
| T48 | R12    | Add cards, close app, open app, `deck select 1`, `cards`              | Cards and mastery still there                        | Same data shown                                                  | Pass   |
| T49 | R12    | `flashcards.json` contains `{bad`                                     | Data file is corrupted. Starting with empty data     | Same message and app starts empty                                | Pass   |
| T50 | R12    | `flashcards.json` does not exist                                      | App starts with empty data, no crash                 | Starts empty and no crash                                        | Pass   |
| T51 | R1-R12 | `foo`, `deck foo`                                                     | Unknown command and deck usage message               | Same messages                                                    | Pass   |
| T52 | R1-R12 | `exit`                                                                | Bye!                                                 | Same messages                                                    | Pass   |

## Run 2 (after fixing T27-T32)

| ID  | Actual                                                    | Result |
| --- | --------------------------------------------------------- | ------ |
| T27 | Quiz on active deck starts, question shown, answer scored | Pass   |
| T28 | Quiz on deck 2 starts                                     | Pass   |
| T29 | Deck not found                                            | Pass   |
| T30 | Please enter a number                                     | Pass   |
| T31 | Select a deck first                                       | Pass   |
| T32 | This deck is empty                                        | Pass   |

## Summary

52 test cases. Run 1: 46 pass, 6 fail
All 6 failures (T27-T32, R8) have one cause: the `quiz` command in `main()` only handles `quiz all`, and `run_deck_quiz()` from the design does not exist yet
Run 2: all 52 pass.
