# **Project 4 – Test Plan and Results**

**Team:** Team 3  
**Course:** CS 2430-502  
**Project:** Monopoly Simulator  
**Verification Lead:** Dominique Frank

## **1\. Testing Overview**

For this project, I tested the Monopoly simulation to make sure the board, cards, movement, and jail strategies were working correctly. I also checked the simulation results to make sure the program was collecting the right data.

After the first round of testing, we made some smaller changes to fix issues with Jail, landing counts, and card handling. I then ran the updated tests again.

## **2\. Board and Card Tests**

**Test 1: Board Spaces**

Expected: All 40 Monopoly spaces are in the correct order.

Actual: All 40 spaces were correct.

Result: PASS

**Test 2: Board Movement**

Expected: Moving past space 39 wraps the player back around the board.

Actual: Moving 2 spaces from 39 correctly moved the player to space 1\.

Result: PASS

**Test 3: Chance and Community Chest**

Expected: Cards move the player to the correct spaces when needed.

Actual: Tested movement to Illinois Avenue and Jail. The card effects worked correctly.

Result: PASS

**Test 4: Card Decks**

Expected: Cards shuffle correctly, and Get Out of Jail Free cards stay out of the deck until used.

Actual: The original code had an issue with the Jail Free card name. After fixing it, the card was held instead of being discarded immediately.

Result: PASS

## **3\. Movement Tests**

**Test 5: Dice Rolls**

Expected: The player moves based on the total of both dice.

Actual: Dice movement worked correctly.

Result: PASS

**Test 6: Doubles**

Expected: Rolling doubles allows another roll during the same turn.

Actual: The player moves correctly, but the next roll is handled as a separate turn.

Result: FAIL

**Test 7: Three Doubles**

Expected: Rolling doubles three times in the same turn sends the player to Jail.

Actual: The program tracks consecutive doubles across separate turns instead of handling them in one turn.

Result: FAIL

**Test 8: Go to Jail**

Expected: Landing on space 30 sends the player to Jail.

Actual: The player was sent to space 10 correctly.

Result: PASS

**Test 9: Landing Counts**

Expected: Each simulated turn records one final position.

Actual: After fixing the extra movement and counting turns spent in Jail, the landing-count test passed.

Result: PASS

## **4\. Jail Strategy Tests**

**Test 10: Strategy A**

Expected: The player leaves Jail immediately on their next turn.

Actual: The player left Jail and moved using one dice roll after the fix.

Result: PASS

**Test 11: Strategy B**

Expected: The player tries for doubles up to three times and leaves on the fourth turn if unsuccessful.

Actual: After the changes, the player stayed in Jail during the three failed attempts and left on the fourth turn.

Result: PASS

**Test 12: Get Out of Jail Free**

Expected: The player uses the card immediately, and it returns to the correct deck.

Actual: The card now tracks which deck it came from and returns to that deck when used.

Result: PASS

**Test 13: Jail Reset**

Expected: The jail counter resets after leaving Jail.

Actual: The counter reset correctly.

Result: PASS

## **5\. Simulation Tests**

**Test 14: Simulation Sizes**

Expected: The program runs 1,000, 10,000, 100,000, and 1,000,000 turns.

Actual: All four simulation sizes were included and passed the automated test.

Result: PASS

**Test 15: Independent Runs**

Expected: 10 runs for each strategy, giving us 80 datasets total.

Actual: The batch-output test confirmed all 80 datasets were generated.

Result: PASS

**Test 16: Landing Percentages**

Expected: Landing counts match the number of turns, and percentages add up to around 100%.

Actual: The original code had incorrect landing totals. After fixing the extra rolls and Jail counting, the updated landing-count and percentage tests passed.

Result: PASS

**Test 17: Strategy Comparison**

Expected: The program gives a summary comparing the most-landed-on spaces for both strategies.

Actual: Added a summary showing the top five spaces and the biggest percentage differences between the two strategies.

Result: PASS

**Test 18: Output Files**

Expected: All datasets contain the 40 spaces, landing counts, and percentages.

Actual: The CSV output test passed with the correct columns and 40 spaces.

Result: PASS

## **6\. Final Test Results**

**Total Tests:** 18  
**Passed:** 16  
**Failed:** 2  
**Not Tested:** 0

The first round of testing had 9 passing and 9 failing tests. After making some smaller changes to the code, we improved the results to 16 passing and 2 failing.

Most of the problems were related to extra dice rolls when leaving Jail, landing counts, and Get Out of Jail Free cards.

The remaining two failures are related to how doubles are handled.

## **7\. Issues and Team Discussion**

We discussed how doubles should work since our simulation only has one player. Victor wanted to keep the current approach where each dice roll is handled separately, even if doubles are rolled.

We decided to leave that part of the code alone for now rather than changing the turn system.

We also discussed whether turns spent in Jail should count as landings. Originally, the program didn't count unsuccessful Jail turns because the player wasn't moving. We changed this so the landing totals would match the number of simulated turns.

The other fixes were mostly smaller changes to the Jail strategies, card handling, and simulation output.

## **8\. Final Notes**

Overall, the updated program passed 16 of the 18 tests. The board, cards, jail strategies, and simulation output passed the updated automated checks.

The only remaining issues are the two doubles tests, which relate to how our team decided to handle turns in the single-player simulation. This approach is different from the assignment's complete-turn rule.

The updated test results give us a better idea of which parts of the program are working and what differences still need to be documented before submission.

