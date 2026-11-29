
# Team 3 - Project 4 Verification Tests
# Dominique Frank - Verification Lead
# CS 2430-502

import unittest
import csv
import os
import io
import tempfile
import contextlib
from pathlib import Path
from unittest.mock import Mock, patch
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import main
from board import initialize_board
from deck import Deck
from engine import MonopolySimulation


def total(sim):
    return sum(s.landing_count for s in sim.board)


def batch_check():
    # Tests CSV generation without running millions of turns
    calls = []

    class FakeSimulation:
        def __init__(self, jail_strategy="A"):
            self.strategy = jail_strategy
            self.board = initialize_board()

        def reset_simulation(self):
            for s in self.board:
                s.landing_count = 0

        def run_simulation(self, n):
            calls.append((self.strategy, n))
            self.board[0].landing_count = n

    old_dir = os.getcwd()

    with tempfile.TemporaryDirectory() as folder:
        try:
            os.chdir(folder)
            output = io.StringIO()

            with patch.object(main, "MonopolySimulation", FakeSimulation):
                with contextlib.redirect_stdout(output):
                    main.run_batch_experiments()

            paths = list(Path("output_data").glob("*.csv"))

            with paths[0].open(newline="") as f:
                rows = list(csv.DictReader(f))

            return calls, paths, rows, output.getvalue().lower()

        finally:
            os.chdir(old_dir)


class Project4Tests(unittest.TestCase):

    # Board and Cards

    def test_01_board_spaces(self):
        board = initialize_board()
        self.assertEqual(
            [s.index for s in board],
            list(range(40))
        )
        self.assertEqual(board[30].square_type, "GoToJail")

    def test_02_board_wraparound(self):
        sim = MonopolySimulation()
        sim.player.position = 39
        sim.move_player(2)
        self.assertEqual(sim.player.position, 1)

    def test_03_card_movement(self):
        sim = MonopolySimulation()
        sim.player.position = 7
        sim.execute_chance_card("Advance to Illinois Avenue")
        self.assertEqual(sim.player.position, 24)

        sim.player.position = 2
        sim.execute_chest_card("Go to Jail")
        self.assertTrue(sim.player.in_jail)
        self.assertEqual(sim.player.position, 10)

    def test_04_deck_and_jail_card(self):
        deck = Deck(["Card A", "Card B"])

        self.assertEqual(
            {deck.draw_card(), deck.draw_card()},
            {"Card A", "Card B"}
        )

        self.assertIsNotNone(deck.draw_card())

        jail_deck = Deck(["Get Out of Jail Free"])
        jail_deck.draw_card()

        self.assertIsNone(jail_deck.draw_card())

    # Movement

    def test_05_dice_movement(self):
        sim = MonopolySimulation()
        sim.roll_dice = Mock(return_value=(1, 2, False))
        sim.take_turn()

        self.assertEqual(sim.player.position, 3)
        self.assertEqual(total(sim), 1)

    def test_06_doubles_continue_same_turn(self):
        sim = MonopolySimulation()
        sim.player.position = 3

        sim.roll_dice = Mock(side_effect=[
            (1, 1, True),
            (2, 2, True),
            (1, 2, False)
        ])

        sim.take_turn()

        self.assertEqual(sim.roll_dice.call_count, 3)
        self.assertEqual(sim.player.position, 12)

    def test_07_three_doubles_send_to_jail(self):
        sim = MonopolySimulation()
        sim.player.position = 3

        sim.roll_dice = Mock(side_effect=[
            (1, 1, True),
            (2, 2, True),
            (3, 3, True)
        ])

        sim.take_turn()

        self.assertEqual(sim.roll_dice.call_count, 3)
        self.assertTrue(sim.player.in_jail)

    def test_08_go_to_jail(self):
        sim = MonopolySimulation()
        sim.player.position = 30
        sim.apply_square_effect()

        self.assertTrue(sim.player.in_jail)
        self.assertEqual(sim.player.position, 10)

    def test_09_one_landing_per_turn(self):
        sim = MonopolySimulation("A")
        sim.send_to_jail()

        sim.roll_dice = Mock(return_value=(1, 2, False))
        sim.take_turn()

        self.assertEqual(total(sim), 1)

    # Jail Strategies

    def test_10_strategy_a(self):
        sim = MonopolySimulation("A")
        sim.send_to_jail()

        sim.roll_dice = Mock(return_value=(1, 2, False))
        sim.take_turn()

        self.assertEqual(sim.roll_dice.call_count, 1)
        self.assertEqual(sim.player.position, 13)

    def test_11_strategy_b(self):
        sim = MonopolySimulation("B")
        sim.send_to_jail()

        sim.roll_dice = Mock(side_effect=[
            (1, 2, False),
            (1, 2, False),
            (1, 2, False),
            (2, 3, False)
        ])

        for _ in range(3):
            sim.take_turn()
            self.assertTrue(sim.player.in_jail)

        sim.take_turn()

        self.assertFalse(sim.player.in_jail)
        self.assertEqual(sim.player.position, 15)

    def test_12_jail_card_returned(self):
        sim = MonopolySimulation("A")
        sim.player.position = 7

        sim.chance_deck.draw_pile = ["Get Out of Jail Free"]
        sim.chance_deck.discard_pile = []

        sim.apply_square_effect()

        self.assertEqual(sim.player.jail_free_cards, 1)
        self.assertNotIn(
            "Get Out of Jail Free",
            sim.chance_deck.discard_pile
        )

        sim.send_to_jail()
        sim.roll_dice = Mock(return_value=(1, 2, False))
        sim.take_turn()

        self.assertIn(
            "Get Out of Jail Free",
            sim.chance_deck.discard_pile
        )

    def test_13_jail_reset(self):
        sim = MonopolySimulation()
        sim.send_to_jail()
        sim.player.jail_turns = 2
        sim.send_to_jail()

        self.assertEqual(sim.player.jail_turns, 0)
        self.assertEqual(sim.player.consecutive_doubles, 0)

    # Simulation and Output

    def test_14_simulation_sizes(self):
        calls, _, _, _ = batch_check()

        self.assertEqual(
            {n for _, n in calls},
            {1000, 10000, 100000, 1000000}
        )

    def test_15_eighty_datasets(self):
        calls, paths, _, _ = batch_check()

        self.assertEqual(len(calls), 80)
        self.assertEqual(len(paths), 80)
        self.assertEqual(
            len(set((s, n) for s, n in calls)),
            8
        )

    def test_16_landing_percentages(self):
        for strategy in ("A", "B"):
            sim = MonopolySimulation(strategy)
            sim.run_simulation(1000)

            self.assertEqual(total(sim), 1000)

            percentage = sum(
                s.landing_count / 1000 * 100
                for s in sim.board
            )

            self.assertAlmostEqual(percentage, 100)

    def test_17_summary(self):
        _, _, _, output = batch_check()

        self.assertIn("top", output)
        self.assertIn("converg", output)

    def test_18_csv_format(self):
        _, _, rows, _ = batch_check()

        self.assertEqual(len(rows), 40)

        self.assertEqual(
            list(rows[0]),
            ["Index", "SquareName",
             "LandingCount", "Percentage"]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
