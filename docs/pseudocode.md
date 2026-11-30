# Pseudocode: Programming Project 4 (Monopoly Simulation)

A single-player Monopoly movement simulator. The player starts on GO and repeatedly takes turns according to the (slightly simplified) classic rules.

Unlike a full Monopoly implementation, this project is focused on movement, Chance/Community Chest behavior, and jail rules, because those are the parts that determine where a player ends up on the board. We are not modeling money, auctions, property purchases, or player-versus-player strategy.

One complete player turn includes:
- Rolling two dice and moving forward that many spaces. 
- Tracking consecutive doubles; on the third consecutive double in a single turn, send the player to Jail. 
- Resolving Chance/Community Chest cards, including cards that move the player to specific squares or to Jail. 
- Resolving the “Go to Jail” square. 
- Incrementing the landing counter for the square you end on (after all movement effects are resolved).

# Pseudocode

1. Board and square data (board.py)

The board contains exactly 40 squares, numbered 0 through 39. Each square stores its board index, display name, square type, and landing count.

    CLASS Square:
        DATA:
            index
            name
            square_type
            landing_count

    CONSTRUCTOR Square(index, name, square_type):
        self.index         = index
        self.name          = name
        self.square_type   = square_type
        self.landing_count = 0

    METHOD reset_count():
        self.landing_count = 0

    FUNCTION initialize_board():
        board = list containing the following 40 Square records in order:
             0  GO                         GO
             1  Mediterranean Avenue       Property
             2  Community Chest 1          CommunityChest
             3  Baltic Avenue              Property
             4  Income Tax                 Tax
             5  Reading Railroad           Railroad
             6  Oriental Avenue            Property
             7  Chance 1                   Chance
             8  Vermont Avenue             Property
             9  Connecticut Avenue         Property
            10  Jail / Just Visiting       Jail
            11  St. Charles Place          Property
            12  Electric Company           Utility
            13  States Avenue              Property
            14  Virginia Avenue            Property
            15  Pennsylvania Railroad      Railroad
            16  St. James Place            Property
            17  Community Chest 2          CommunityChest
            18  Tennessee Avenue           Property
            19  New York Avenue            Property
            20  Free Parking               FreeParking
            21  Kentucky Avenue            Property
            22  Chance 2                   Chance
            23  Indiana Avenue             Property
            24  Illinois Avenue            Property
            25  B. & O. Railroad           Railroad
            26  Atlantic Avenue            Property
            27  Ventnor Avenue             Property
            28  Water Works                Utility
            29  Marvin Gardens             Property
            30  Go To Jail                 GoToJail
            31  Pacific Avenue             Property
            32  North Carolina Avenue      Property
            33  Community Chest 3          CommunityChest
            34  Pennsylvania Avenue        Property
            35  Short Line                 Railroad
            36  Chance 3                   Chance
            37  Park Place                 Property
            38  Luxury Tax                 Tax
            39  Boardwalk                  Property

        RETURN board

    CONSTANT BOARD_SIZE = 40
    CONSTANT GO_INDEX = 0
    CONSTANT JAIL_INDEX = 10
    CONSTANT GO_TO_JAIL_INDEX = 30

The square type determines whether landing on the square requires another action. 

2. Card definitions (cards.py)

Each card contains a unique identifier, a description, and an action type. Movement cards also store their destination or movement rule.

    CLASS Card:
        DATA:
            card_id
            description
            action
            destination

    CONSTRUCTOR Card(card_id, description, action, destination = NONE):
        self.card_id = card_id
        self.description = description
        self.action = action
        self.destination = destination


Chance card action types:

    MOVE_TO_GO
    MOVE_TO_BOARDWALK
    MOVE_TO_ILLINOIS
    MOVE_TO_ST_CHARLES
    MOVE_TO_READING_RAILROAD
    MOVE_TO_NEAREST_RAILROAD
    MOVE_TO_NEAREST_UTILITY
    MOVE_BACK_THREE
    GO_TO_JAIL
    GET_OUT_OF_JAIL_FREE
    NO_MOVEMENT

Community Chest card action types:

    MOVE_TO_GO
    GO_TO_JAIL
    GET_OUT_OF_JAIL_FREE
    NO_MOVEMENT


    FUNCTION create_chance_cards():
        RETURN a list of the 16 Chance cards:
            1 card that moves to Boardwalk
            1 card that moves to GO
            1 card that moves to Illinois Avenue
            1 card that moves to St. Charles Place
            2 cards that move to the nearest Railroad
            1 card that moves to the nearest Utility
            1 Get Out of Jail Free card
            1 card that moves backward 3 spaces
            1 card that sends the player to Jail
            1 card that moves to Reading Railroad
            5 cards that do not move the player


    FUNCTION create_community_chest_cards():
        RETURN a list of the 16 Community Chest cards:
            1 card that moves to GO
            1 Get Out of Jail Free card
            1 card that sends the player to Jail
            13 cards that do not move the player

3. Deck behavior (deck.py)

Chance and Community Chest are separate decks. Each deck keeps a shuffled draw pile and a discard pile.

A Get Out of Jail Free card is not placed into the discard pile when drawn. It remains outside the deck while the player owns it. When the card is used, it is returned to the discard pile of the deck from which it came.

    CLASS Deck:
        DATA:
            name
            initial_cards
            draw_pile
            discard_pile

    CONSTRUCTOR Deck(card_list, name):
        self.name          = name
        self.initial_cards = copy of card_list
        reset_deck()

    METHOD reset_deck():
        self.draw_pile    = copy of self.initial_cards
        self.discard_pile = empty list
        shuffle self.draw_pile

    METHOD reshuffle_discards():
        IF self.draw_pile is empty:
            self.draw_pile    = copy of self.discard_pile
            self.discard_pile = empty list
            shuffle self.draw_pile

    METHOD draw_card():
        IF self.draw_pile is empty:
            reshuffle_discards()

        IF self.draw_pile is still empty:
            RETURN NONE

        card = remove the first card from self.draw_pile

        IF card.action is not GET_OUT_OF_JAIL_FREE:
            add card to self.discard_pile

        RETURN card

    METHOD return_jail_card(card):
        add card to self.discard_pile

4. Player state (player.py)

The player starts on GO and is initially not in Jail.

    CLASS Player:
        DATA:
            position
            in_jail
            jail_attempts
            held_jail_cards

    CONSTRUCTOR Player():
        self.position = GO_INDEX
        self.in_jail = FALSE
        self.jail_attempts = 0
        self.held_jail_cards = empty list

The held_jail_cards list stores both the card and its source deck:

    HeldJailCard:
        card
        source_deck

5. Simulation engine setup (engine.py)

The simulation engine owns the board, both decks, the player, the selected jail strategy, and counters used to validate the simulation.

    CLASS MonopolySimulation:
        DATA:
            jail_strategy
            board
            chance_deck
            chest_deck
            player
            completed_turns
            dice_rolls
            jail_entries
            resolved_landings

    CONSTRUCTOR MonopolySimulation(jail_strategy):
        IF jail_strategy is not "A" or "B":
            report invalid strategy

        self.jail_strategy = jail_strategy
        self.board = initialize_board()
        self.chance_deck = Deck(create_chance_cards(), "Chance")
        self.chest_deck = Deck(create_community_chest_cards(), "Community Chest")
        self.player = new Player()
        self.completed_turns = 0
        self.dice_rolls = 0
        self.jail_entries = 0
        self.resolved_landings = 0


    METHOD roll_dice():
        die1 = random integer from 1 through 6
        die2 = random integer from 1 through 6
        self.dice_rolls = self.dice_rolls + 1

        RETURN die1, die2, (die1 equals die2)

6. Sending the player to Jail

This operation is used for the Go To Jail square, a Chance card, a Community Chest card, and the third consecutive double.

    METHOD send_to_jail():
        self.player.position      = JAIL_INDEX
        self.player.in_jail       = TRUE
        self.player.jail_attempts = 0
        self.jail_entries         = self.jail_entries + 1

        RETURN SENT_TO_JAIL

7. Get Out of Jail Free card handling


    METHOD give_jail_card_to_player(card, source_deck):
        held = record containing card and source_deck
        add held to self.player.held_jail_cards


    METHOD use_jail_card():
        IF self.player.held_jail_cards is empty:
            RETURN FALSE

        held = remove the first entry from self.player.held_jail_cards
        held.source_deck.return_jail_card(held.card)

        self.player.in_jail       = FALSE
        self.player.jail_attempts = 0

        RETURN TRUE

8. Board movement helpers

    
    METHOD move_forward(number_of_spaces):
        self.player.position = (self.player.position + number_of_spaces) MOD BOARD_SIZE

    METHOD nearest_railroad(position):
        IF position is 36, 37, 38, 39, 0, 1, 2, 3, or 4:
            RETURN 5
        ELSE IF position is from 5 through 14:
            RETURN 15
        ELSE IF position is from 15 through 24:
            RETURN 25
        ELSE:
            RETURN 35


    METHOD nearest_utility(position):
        IF position is from 12 through 27:
            RETURN 28
        ELSE:
            RETURN 12

9. Resolving Chance cards

Drawing a movement card changes the player's position. Drawing a cash-only card leaves the player on the Chance square.

    METHOD execute_chance_card(card):
        SWITCH card.action:

            CASE MOVE_TO_GO:
                self.player.position = 0
                RETURN POSITION_CHANGED

            CASE MOVE_TO_BOARDWALK:
                self.player.position = 39
                RETURN POSITION_CHANGED

            CASE MOVE_TO_ILLINOIS:
                self.player.position = 24
                RETURN POSITION_CHANGED

            CASE MOVE_TO_ST_CHARLES:
                self.player.position = 11
                RETURN POSITION_CHANGED

            CASE MOVE_TO_READING_RAILROAD:
                self.player.position = 5
                RETURN POSITION_CHANGED

            CASE MOVE_TO_NEAREST_RAILROAD:
                self.player.position = nearest_railroad(self.player.position)
                RETURN POSITION_CHANGED

            CASE MOVE_TO_NEAREST_UTILITY:
                self.player.position = nearest_utility(self.player.position)
                RETURN POSITION_CHANGED

            CASE MOVE_BACK_THREE:
                self.player.position = (self.player.position - 3) MOD BOARD_SIZE
                RETURN POSITION_CHANGED

            CASE GO_TO_JAIL:
                send_to_jail()
                RETURN SENT_TO_JAIL

            CASE GET_OUT_OF_JAIL_FREE:
                give_jail_card_to_player(card, self.chance_deck)
                RETURN NO_POSITION_CHANGE

            CASE NO_MOVEMENT:
                RETURN NO_POSITION_CHANGE

10. Resolving Community Chest cards

    
    METHOD execute_community_chest_card(card):
        SWITCH card.action:

            CASE MOVE_TO_GO:
                self.player.position = 0
                RETURN POSITION_CHANGED

            CASE GO_TO_JAIL:
                send_to_jail()
                RETURN SENT_TO_JAIL

            CASE GET_OUT_OF_JAIL_FREE:
                give_jail_card_to_player(card, self.chest_deck)
                RETURN NO_POSITION_CHANGE

            CASE NO_MOVEMENT:
                RETURN NO_POSITION_CHANGE

11. Resolving a final position

The resolver continues until the player reaches a square that does not cause additional movement.

    METHOD resolve_position():
        resolution_complete = FALSE

        WHILE resolution_complete is FALSE:
            square = self.board[self.player.position]

        IF square.square_type is "GoToJail":
            send_to_jail()
            resolution_complete = TRUE

        ELSE IF square.square_type is "Chance":
            card = self.chance_deck.draw_card()
            result = execute_chance_card(card)

            IF result is NO_POSITION_CHANGE:
                resolution_complete = TRUE
            ELSE IF result is SENT_TO_JAIL:
                resolution_complete = TRUE
            ELSE:
                # The player moved, so inspect the destination square.
                resolution_complete = FALSE

        ELSE IF square.square_type is "CommunityChest":
            card = self.chest_deck.draw_card()
            result = execute_community_chest_card(card)

            IF result is NO_POSITION_CHANGE:
                resolution_complete = TRUE
            ELSE IF result is SENT_TO_JAIL:
                resolution_complete = TRUE
            ELSE:
                resolution_complete = FALSE

        ELSE:
            resolution_complete = TRUE

        self.board[self.player.position].landing_count = self.board[self.player.position].landing_count + 1

        self.resolved_landings = self.resolved_landings + 1

        RETURN self.player.position

12. Strategy A: Immediate Exit

If you have a Get Out of Jail Free card, use it immediately. Otherwise, assume you paid the $50 and leave Jail immediately on your next turn.

    METHOD begin_jail_turn_strategy_a():
        IF use_jail_card() is TRUE:
            RETURN RELEASED_BEFORE_ROLL

        self.player.in_jail       = FALSE
        self.player.jail_attempts = 0

        RETURN RELEASED_BEFORE_ROLL


13. Strategy B: Try for Doubles

If you have a Get Out of Jail Free card, use it immediately. Otherwise, attempt to roll doubles for up to 3 turns; if unsuccessful after 3 attempts, assume you paid the $50 and leave Jail on the 4th turn.

    METHOD begin_jail_turn_strategy_b():
        IF use_jail_card() is TRUE:
            RETURN RELEASED_BEFORE_ROLL

    IF self.player.jail_attempts is less than 3:
        die1, die2, is_double = roll_dice()

        IF is_double:
            self.player.in_jail = FALSE
            self.player.jail_attempts = 0

            move_forward(die1 + die2)
            resolve_position()

            RETURN TURN_COMPLETED_FROM_JAIL_ROLL

        ELSE:
            self.player.jail_attempts = self.player.jail_attempts + 1

            # The player remains in Jail. Jail is the final location for this turn, so record it once.
            self.board[JAIL_INDEX].landing_count = self.board[JAIL_INDEX].landing_count + 1
            self.resolved_landings = self.resolved_landings + 1

            RETURN TURN_COMPLETED_STILL_IN_JAIL

    ELSE:
        # Fourth turn: pay before rolling.
        self.player.in_jail = FALSE
        self.player.jail_attempts = 0

        RETURN RELEASED_BEFORE_ROLL

14. Selecting the jail strategy


    METHOD handle_jail_start_of_turn():
        IF self.jail_strategy is "A":
            RETURN begin_jail_turn_strategy_a()
        ELSE:
            RETURN begin_jail_turn_strategy_b()

15. One complete player turn

A turn can contain more than one dice roll because rolling doubles allows another roll.  The simulation counts complete turns, not individual dice rolls.

    METHOD take_turn():
        consecutive_doubles = 0

        IF self.player.in_jail:
            jail_result = handle_jail_start_of_turn()

            IF jail_result is TURN_COMPLETED_STILL_IN_JAIL:
                self.completed_turns = self.completed_turns + 1
                RETURN

            IF jail_result is TURN_COMPLETED_FROM_JAIL_ROLL:
                self.completed_turns = self.completed_turns + 1
                RETURN

        # RELEASED_BEFORE_ROLL continues into the normal roll loop.

        turn_finished = FALSE

        WHILE turn_finished is FALSE:
            die1, die2, is_double = roll_dice()

            IF is_double:
                consecutive_doubles = consecutive_doubles + 1
            ELSE:
                consecutive_doubles = 0

            IF consecutive_doubles equals 3:
                send_to_jail()
                self.board[JAIL_INDEX].landing_count = self.board[JAIL_INDEX].landing_count + 1
                self.resolved_landings = self.resolved_landings + 1
                turn_finished = TRUE
                CONTINUE

        move_forward(die1 + die2)
        resolve_position()

        IF self.player.in_jail:
            # Go To Jail or a card ended the turn.
            turn_finished = TRUE

        ELSE IF is_double:
            # Roll again during the same complete turn.
            turn_finished = FALSE

        ELSE:
            turn_finished = TRUE

        self.completed_turns = self.completed_turns + 1

16. Running one independent simulation

    
    METHOD run_simulation(target_turns):
        WHILE self.completed_turns is less than target_turns:
            take_turn()

    RETURN copy of the 40 landing counts

17. Resetting simulation state

Each independent run must begin with a new player, zero landing counts, and newly shuffled decks.

    METHOD reset_simulation():
        FOR EACH square IN self.board:
            square.reset_count()

        self.player = new Player()
        self.completed_turns = 0
        self.dice_rolls = 0
        self.jail_entries = 0
        self.resolved_landings = 0

        self.chance_deck.reset_deck()
        self.chest_deck.reset_deck()

18. Creating one dataset (batch_runner.py)

    
    CONSTANT TURN_COUNTS = [1000, 10000, 100000, 1000000]
    CONSTANT STRATEGIES  = ["A", "B"]
    CONSTANT RUNS_PER_CONFIGURATION = 10

    FUNCTION build_dataset(simulation, strategy, n, run_number):
        rows = empty list

        FOR EACH square IN simulation.board:
            percentage = (square.landing_count / n) * 100

            row = {
                strategy,
                n,
                run_number,
                square.index,
                square.name,
                square.square_type,
                square.landing_count,
                percentage
            }

            add row to rows

        RETURN rows


    FUNCTION save_dataset(rows, strategy, n, run_number):
        filename =
            "output_data/strategy_" + strategy +
            "_n_" + n +
            "_run_" + run_number + ".csv"

        open filename for writing

        write CSV header:
            Strategy,
            Turns,
            Run,
            Index,
            SquareName,
            SquareType,
            LandingCount,
            Percentage

        FOR EACH row IN rows:
            write row to the CSV file

        close file


19. Producing all 80 required datasets

There are:

    2 strategies * 4 turn counts * 10 independent runs = 80 datasets

Each dataset contains 40 rows, one for each board square.

    PROCEDURE run_batch_experiments():
        create output_data directory if it does not exist

        all_datasets = empty collection

        FOR EACH strategy IN STRATEGIES:
            print "Running Strategy", strategy

            FOR EACH n IN TURN_COUNTS:
                print "Simulating", n, "turns"

                FOR run_number FROM 1 TO 10:
                    simulation = new MonopolySimulation(strategy)
                    simulation.run_simulation(n)

                dataset = build_dataset(simulation, strategy, n, run_number)

                save_dataset(dataset, strategy, n, run_number)

                add dataset to all_datasets

                print:
                    strategy,
                    n,
                    run number,
                    completed turns,
                    dice rolls,
                    resolved landings,
                    jail entries,
                    output filename

        create comparative summaries from all_datasets
        print "All 80 datasets generated"

        RETURN all_datasets