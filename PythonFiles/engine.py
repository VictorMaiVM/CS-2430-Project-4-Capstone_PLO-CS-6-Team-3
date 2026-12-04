
#Team name:     Team 3
#Team members:  Dominique Frank, Victor Mai, Erich Mundt
#Course:        CS 2430, section 502
#Project:       Programming Project 4

import random
from board import initialize_board
from deck import Deck
from player import Player

# Simulation engine managing board squares, cards, dice, and turn execution.
class MonopolySimulation:

    def __init__(self, jail_strategy="A"):
        self.jail_strategy = jail_strategy
        self.board = initialize_board()

        self.chance_deck = Deck([
            "Advance to Boardwalk",
            "Advance to Go (Collect $200)",
            "Advance to Illinois Avenue. If you pass Go, collect $200",
            "Advance to St. Charles Place. If you pass Go, collect $200",
            "Advance to the nearest Railroad",
            "Advance to the nearest Railroad",
            "Advance token to nearest Utility",
            "Bank pays you dividend of $50",
            "Get Out of Jail Free",
            "Go Back 3 Spaces",
            "Go to Jail. Go directly to Jail, do not pass Go, do not collect $200",
            "Make general repairs on all your property",
            "Speeding fine $15",
            "Take a trip to Reading Railroad. If you pass Go, collect $200",
            "You have been elected Chairman of the Board. Pay each player $50",
            "Your building loan matures. Collect $150"
        ], "Chance")

        self.chest_deck = Deck([
            "Advance to Go (Collect $200)",
            "Bank error in your favor. Collect $200",
            "Doctor’s fee. Pay $50",
            "From sale of stock you get $50",
            "Get Out of Jail Free",
            "Go to Jail. Go directly to jail, do not pass Go, do not collect $200",
            "Holiday fund matures. Receive $100",
            "Income tax refund. Collect $20",
            "It is your birthday. Collect $10 from every player",
            "Life insurance matures. Collect $100",
            "Pay hospital fees of $100",
            "Pay school fees of $50",
            "Receive $25 consultancy fee",
            "You are assessed for street repair",
            "You have won second prize in a beauty contest. Collect $10",
            "You inherit $100"
        ], "CommunityChest")

        self.player = Player()
        self.total_moves = 0

    # Rolls two 6-sided dice. Returns (die1, die2, is_double).
    def roll_dice(self):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        return d1, d2, (d1 == d2)

    # Sends the player directly to Jail (Square 10).
    def send_to_jail(self):
        self.player.position = 10
        self.player.in_jail = True
        self.player.jail_turns = 0
        self.player.consecutive_doubles = 0

    # Uses and returns a Get Out of Jail Free card.
    def use_jail_free_card(self):
        self.player.jail_free_cards -= 1
        source = self.player.jail_free_sources.pop(0)

        if source == "Chance":
            self.chance_deck.return_jail_card()
        else:
            self.chest_deck.return_jail_card()

        self.player.in_jail = False
        self.player.jail_turns = 0
        self.player.consecutive_doubles = 0

    # Executes normal dice rolls for a player who is already free from Jail.
    def execute_normal_rolls(self):
        self.player.consecutive_doubles = 0

        while True:
            d1, d2, is_double = self.roll_dice()

            if is_double:
                self.player.consecutive_doubles += 1

                # On the third consecutive double, the player goes directly to Jail and does not move by the third dice total.
                if self.player.consecutive_doubles == 3:
                    self.send_to_jail()
                    return
            else:
                self.player.consecutive_doubles = 0

            self.move_player(d1 + d2)

            # Being sent to Jail ends the turn.
            if self.player.in_jail:
                return

            # A non-double ends the complete turn.
            if not is_double:
                return

    # Handles player turn execution while in jail based on strategy A or B.
    def handle_jail_turn(self):

        # Use a Get Out of Jail Free card if available.
        if self.player.jail_free_cards > 0:
            self.use_jail_free_card()
            self.execute_normal_rolls()
            return

        # Strategy A pays before rolling and leaves Jail immediately.
        if self.jail_strategy == "A":
            self.player.in_jail = False
            self.player.jail_turns = 0
            self.player.consecutive_doubles = 0
            self.execute_normal_rolls()
            return

        # Strategy B attempts to roll doubles for up to three Jail turns.
        if self.player.jail_turns < 3:
            d1, d2, is_double = self.roll_dice()

            # Doubles escapes Jail and move the player. No additional roll given.
            if is_double:
                self.player.in_jail = False
                self.player.jail_turns = 0
                self.player.consecutive_doubles = 0
                self.move_player(d1 + d2)
                return

            # The player remains in Jail after an unsuccessful attempt.
            self.player.jail_turns += 1
            return

        # The player pays to escape before rolling.
        self.player.in_jail = False
        self.player.jail_turns = 0
        self.player.consecutive_doubles = 0
        self.execute_normal_rolls()

    # Moves player forward by specified steps, wrapping around the 40 squares.
    def move_player(self, steps):
        self.player.position = (self.player.position + steps) % 40
        self.apply_square_effect()

    # Applies landing effects for the current square and handles recursive card triggers.
    def apply_square_effect(self):
        sq = self.board[self.player.position]

        if sq.square_type == "GoToJail":
            self.send_to_jail()
            return

        if sq.square_type == "Chance":
            card = self.chance_deck.draw_card()
            self.execute_chance_card(card)
            return

        if sq.square_type == "CommunityChest":
            card = self.chest_deck.draw_card()
            self.execute_chest_card(card)
            return

    # Moves the player to a specific square and resolves that square.
    def move_to_square(self, position):
        self.player.position = position
        self.apply_square_effect()

    # Executes the effect of a drawn Chance card.
    def execute_chance_card(self, card):
        if "Advance to Go" in card:
            self.move_to_square(0)

        elif "Illinois Avenue" in card:
            self.move_to_square(24)

        elif "St. Charles Place" in card:
            self.move_to_square(11)

        elif "Reading Railroad" in card:
            self.move_to_square(5)

        elif "Boardwalk" in card:
            self.move_to_square(39)

        elif "Go to Jail" in card:
            self.send_to_jail()

        elif "Go Back 3 Spaces" in card:
            destination = (self.player.position - 3) % 40
            self.move_to_square(destination)

        elif "Get Out of Jail Free" in card:
            self.player.jail_free_cards += 1

            # Remember which deck the card came from.
            self.player.jail_free_sources.append("Chance")

        elif "nearest Railroad" in card:
            pos = self.player.position

            if pos > 35 or pos < 5:
                destination = 5
            elif 5 <= pos < 15:
                destination = 15
            elif 15 <= pos < 25:
                destination = 25
            else:
                destination = 35

            self.move_to_square(destination)

        elif "nearest Utility" in card:
            pos = self.player.position

            if 12 <= pos < 28:
                destination = 28
            else:
                destination = 12

            self.move_to_square(destination)

        else:
            # Cash-only cards do not move the player.
            pass

    # Executes the effect of a drawn Community Chest card.
    def execute_chest_card(self, card):
        if "Advance to Go" in card:
            self.move_to_square(0)

        elif "Go to Jail" in card:
            self.send_to_jail()

        elif "Get Out of Jail Free" in card:
            self.player.jail_free_cards += 1

            # Remember which deck the card came from.
            self.player.jail_free_sources.append("CommunityChest")

        else:
            # Cash-only cards do not move the player.
            pass

    # Simulates a single complete player turn.
    def take_turn(self):
        if self.player.in_jail:
            self.handle_jail_turn()
        else:
            self.execute_normal_rolls()

        # Record the final resolved square for this complete turn.
        self.board[self.player.position].landing_count += 1
        self.total_moves += 1

    # Runs simulation up to target_turns.
    def run_simulation(self, target_turns):
        for _ in range(target_turns):
            self.take_turn()

    # Resets board counts and player state for a new batch run.
    def reset_simulation(self):
        for sq in self.board:
            sq.reset_count()

        self.player = Player()
        self.total_moves = 0
        self.chance_deck.reset_deck()
        self.chest_deck.reset_deck()
