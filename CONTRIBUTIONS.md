# Contributions

Team: Team 3
Course: CS 2430, section 502
Project: Programming Project 4 (Capstone) - Fall 2026

## Role Assignments

| Member          | Project 4 role      |
| --------------- | ------------------- |
| Dominique Frank | Verification Lead   |
| Victor Mai      | Implementation Lead |
| Erich Mundt     | Communications Lead |

Role definitions:

- Implementation Lead: core implementation, integration, main branch health.
- Verification Lead: test plan, edge cases, verification evidence.
- Communications Lead: report assembly, run instructions, deliverable packaging, presentation-quality outputs.

### Dominique Frank

GitHub: D0M, DMF-Offb

| Responsibility                                          | Evidence pointer                                              |
| ------------------------------------------------------- | ------------------------------------------------------------- |
| Wrote the unit tests for the simulation                 | PythonFiles/test_project4.py; commits ae1b1a1, 9311d70        |
| Ran the tests and updated code and tester together      | Commits ae1b1a1, 9311d70; merge cc205be                       |
| Added project files to the repository                   | Commit 2c495a0 ("Add files via upload")                       |
| Located bugs and fixed issues in the code               | PythonFiles/engine.py; handle_jail_turn() and take_turn()     |
| Helped fix Get Out of Jail Free card handling           | PythonFiles/deck.py, player.py, engine.py                     |
| Added the comparative run summary for both strategies   | PythonFiles/main.py; run_batch_experiments()                  |
| Updated the test plan and verified the final code with 18/18 tests passing| docs/test_plan.md; PythonFiles/test_project4.py |

### Victor Mai

GitHub: VictorMaiVM

| Responsibility                                          | Evidence pointer                                              |
| ------------------------------------------------------- | ------------------------------------------------------------- |
| Created the repository                                  | Commit a25aff5 (Initial commit)                               |
| Wrote the complete simulation code                      | Commit 361330b ("Completed Monopoly Simulation"); PythonFiles/|
| Wrote the pseudocode                                    | docs/pseudocode.md; commit e1bd772                            |
| Revised turn logic so consecutive doubles count as one turn | PythonFiles/engine.py; commits 498ce69, 599e28e           |
| Fixed landing count to record only the final landing of each turn | PythonFiles/engine.py, main.py; commit 67b388c      |
| Updated the project plan                                | docs/project_plan.md; commits c547981, 7b5b552                |

### Erich Mundt

GitHub: Wr3stl3r

| Responsibility                                          | Evidence pointer                                              |
| ------------------------------------------------------- | ------------------------------------------------------------- |
| Created the project plan                                | docs/project_plan.md; commits 9c87ffe, 3b7d97a, 29b2f07       |
| Assigned the roles and maintained the task breakdown    | Commits b208098, 97ebaa5, 981a5db, b9303ff, d9dc240           |
| Wrote the README                                        | README.md; commit e3fafd5                                     |
| Created the first draft of this contributions file      | CONTRIBUTIONS.md; commit d288564                              |
| Kept the team on its deadlines                          | Project plan; team communication                              |
| Wrote the team report and analyzed the results          | Team report(Submitted on canvas as a pdf)                     |

## Deliverable Ownership

| Deliverable                                | Owner(s)     | Evidence pointer                                   |
| ------------------------------------------ | ------------ | -------------------------------------------------- |
| Board and data structures (board.py)       | Victor Mai   | PythonFiles/board.py; commit 361330b               |
| Chance / Community Chest decks (deck.py)   | Victor Mai   | PythonFiles/deck.py; commit 361330b                |
| Player state (player.py)                   | Victor Mai   | PythonFiles/player.py; commit 361330b              |
| Turn engine and movement rules (engine.py) | Victor Mai   | PythonFiles/engine.py; commits 498ce69, 599e28e, 67b388c |
| Jail strategies A and B (engine.py)        | Victor Mai   | handle_jail_turn in PythonFiles/engine.py          |
| Batch runner and CSV output (main.py)      | Victor Mai   | PythonFiles/main.py; commit 67b388c                |
| Comparative run summary (Part 5)           | Dominique Frank | PythonFiles/main.py; top 5 results, strategy comparison, landing-count check |
| Unit tests and verification evidence       | Dominique Frank | PythonFiles/test_project4.py; commits ae1b1a1, 9311d70 |
| Test Plan                                  | Dominique Frank | docs/test_plan.md                               |
| Project Plan and design artifacts (docs/)  | Erich Mundt (plan); Victor Mai (pseudocode) | docs/project_plan.md; docs/pseudocode.md |
| Team report                                | Erich Mundt  | Submitted on Canvas as PDF                         |
| README                                     | Erich Mundt  | README.md; commit e3fafd5                          |
| Screencast                                 | All members  | Submitted on Canvas                                |
| Packaging (zip, file naming)               | Erich Mundt  | Submitted on Canvas                                |
