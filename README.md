CS-2430-Project-4-Capstone_PLO-CS-6-Team-3

Monopoly Movement Simulation

Team: Team 3
Members: Dominique Frank, Victor Mai, Erich Mundt
Course: CS 2430, section 502
Project: Programming Project 4 (Capstone) - Fall 2026

What This Project Does

This program simulates a single player moving around a standard Monopoly board (2018 U.S. rules). It does not model money, property purchases, or other players. It only tracks movement: dice rolls, doubles, Chance and Community Chest cards that move the player, and Jail.

The goal is to answer two questions using large numbers of simulated turns:

1. Which squares are landed on most often?
2. Does the "get out of jail" strategy change those probabilities?

The program runs two jail strategies:

- Strategy A (Immediate Exit): Use a Get Out of Jail Free card if held. Otherwise pay $50 and leave Jail on the next turn, moving by that turn's roll.
- Strategy B (Try for Doubles): Use a Get Out of Jail Free card if held. Otherwise try to roll doubles on each of the first 3 turns in Jail. Rolling doubles frees the player, who moves by the roll. If all 3 attempts fail, the player pays $50 and leaves on the 4th turn.

For each strategy it runs 10 independent simulations at n = 1,000, 10,000, 100,000, and 1,000,000 turns, producing 80 datasets in total.

Requirements

- Python 3.14
- No third-party libraries. The program and the tests use only the Python standard library.

Files

| File                        | Purpose                                                                         |
| ----------------------------| ------------------------------------------------------------------------------- |
| PythonFiles/main.py         | Entry point; runs all experiments, writes the CSV files, and prints summaries.  |
| PythonFiles/engine.py       | Simulation engine: dice, turns, movement, cards, and both Jail strategies.      |
| PythonFiles/board.py        | Board squares, square types, and landing counts.                                |
| PythonFiles/deck.py         | Chance and Community Chest decks with discard and reshuffle.                    |
| PythonFiles/player.py       | Player state: position, jail status, doubles, and held jail cards.              |
| PythonFiles/test_project4.py| Unit tests (18 tests).                                                          |
| docs/project_plan.md        | Project Plan, roles, and task breakdown.                                        |
| docs/pseudocode.md          | Pseudocode for the simulation.                                                  |
| docs/Project 4 -Test Plan.md| Test cases and expected results.                                                |
| output_data/                | Generated CSV files (created when the program runs).                            |
| CONTRIBUTIONS.md            | Who did what, with evidence pointers.                                           |

How to Run

1. Keep all the .py files together in the PythonFiles folder.
2. Open a terminal in that folder.
3. Run:

   
   python main.py
   

   (On some systems use python3 main.py.)

4. The program prints progress for each strategy and each value of n. The n = 1,000,000 runs take the longest. When it finishes, it prints a confirmation message.

The output_data/ folder is created in the folder where you run the command.

Output

CSV files

All results are saved in the output_data/ folder. There is one CSV file per dataset (80 in total), named:


strategy_<A or B>_n_<n>_run_<1-10>.csv


For example, strategy_A_n_1000000_run_3.csv is run 3 of Strategy A at 1,000,000 turns.

Each CSV has one row per square (40 rows) and these columns:

| Column       | Meaning                                              |
| -------------| ---------------------------------------------------- |
| Index        | Square number, 0 (GO) to 39 (Boardwalk)              |
| SquareName   | Name of the square                                   |
| LandingCount | Number of times the simulation landed on that square |
| Percentage   | LandingCount / n * 100                               |

Console summary

The comparative run summary is printed to the console and is not saved to a file. It includes:

- The total landings for each strategy and n, checked against the expected total (10 runs x n). A warning prints if they do not match.
- The top 5 most-landed-on squares for each strategy at n = 100,000 and n = 1,000,000, combined over the 10 runs.
- The Strategy A convergence summary: the largest run-to-run range, in percentage points, at each n.
- The Strategy A vs. Strategy B comparison at n = 1,000,000: the largest difference and the top 5 squares where the strategies differ.

Modeling Decisions

These are the choices our team made where the rules or assignment leave room for interpretation.

- What counts as a landing: One landing is counted per turn, on the square where the player ends the turn, after all movement effects are resolved. A turn with several doubles still counts as one landing.
- Go to Jail square (30): never receives a count. A player sent to Jail is placed on square 10, and that square is counted.
- Turns spent sitting in Jail: counted. Under Strategy B, a failed attempt to roll doubles keeps the player in Jail, and that turn is counted as a landing on Jail (square 10).
- Doubles: a double gives the player another roll in the same turn, and the player moves on each roll. The third consecutive double in one turn sends the player to Jail without moving. Being sent to Jail by a square or a card ends the turn.
- Rolling doubles to leave Jail (Strategy B): the player moves by the roll and does not roll again.
- Chance and Community Chest cards: cards that move the player are carried out, and the new square is resolved (for example, Go Back 3 Spaces from the third Chance square lands on Community Chest 3, which draws a card). Cards that only involve money do not move the player, so the player stays on the Chance or Community Chest square.
- Get Out of Jail Free cards: removed from the deck while held, and used immediately when the player is in Jail. A used card is returned to the discard pile of the deck it came from.
- Batch runs: each simulation is independent. The board counts, the player, and both decks are reset before every run.
- Random numbers: Python's built-in random module. No seed is set, so results differ slightly each time the program is run.

Testing

PythonFiles/test_project4.py contains 18 unit tests covering the board, cards, movement, doubles, Jail strategies, landing counts, and CSV output. The test cases and expected results are listed in docs/Project 4 -Test Plan.md.

To run the tests, open a terminal in the PythonFiles folder and run:

python test_project4.py


The tests that check the batch output use a temporary folder, so they do not overwrite your output_data/ files.

Sources

- Hasbro Monopoly rules (2018 U.S. edition), PDF provided on the assignment's Canvas page
- Monopoly board reference image provided with the assignment
- Chance and Community Chest card list provided with the assignment
