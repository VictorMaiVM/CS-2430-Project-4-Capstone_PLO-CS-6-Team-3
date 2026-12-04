
#Team name:     Team 3
#Team members:  Dominique Frank, Victor Mai, Erich Mundt
#Course:        CS 2430, section 502
#Project:       Programming Project 4

import os
import csv
from engine import MonopolySimulation


# Runs 10 independent simulations for each jail-exit strategy for each n turns.
def run_batch_experiments():
    n_turns = [1000, 10000, 100000, 1000000]
    strategies = ["A", "B"]

    os.makedirs("output_data", exist_ok=True)

    # Stores the final results for comparing both strategies.
    final_results = {}

    # Stores percentages from all runs for convergence analysis.
    all_results = {}

    for strategy in strategies:
        print(f"\n--- Running Strategy {strategy} ---")
        sim = MonopolySimulation(jail_strategy=strategy)

        for n in n_turns:
            print(f"Simulating n = {n:,} turns...")

            # Tracks total landings across all 10 runs.
            total_counts = [0] * 40

            run_percentages = []

            for run_idx in range(1, 11):
                sim.reset_simulation()
                sim.run_simulation(n)

                percentages = [
                    (sq.landing_count / n) * 100
                    for sq in sim.board
                ]

                run_percentages.append(percentages)

                total_counts = [
                    total + sq.landing_count
                    for total, sq in zip(total_counts, sim.board)
                ]

                filename = f"output_data/strategy_{strategy}_n_{n}_run_{run_idx}.csv"

                with open(filename, mode="w", newline="") as csv_file:
                    writer = csv.writer(csv_file)
                    writer.writerow([
                        "Index",
                        "SquareName",
                        "LandingCount",
                        "Percentage"
                    ])

                    for sq in sim.board:
                        pct = (sq.landing_count / n) * 100
                        writer.writerow([
                            sq.index,
                            sq.name,
                            sq.landing_count,
                            pct
                        ])

            # Save all 10 runs for the strategy and simulation size.
            all_results[(strategy, n)] = run_percentages

            # Verify that one final landing was recorded per turn.
            actual_landings = sum(total_counts)
            expected_landings = 10 * n

            print(
                f"Total landings: {actual_landings:,} "
                f"(Expected: {expected_landings:,})"
            )

            if actual_landings != expected_landings:
                print(
                    "WARNING: Landing counts do not match turns."
                )

            # Calculate the average landing percentages across all 10 runs.
            aggregate_percentages = [
                count / (10 * n) * 100
                for count in total_counts
            ]

            # Show the most-landed-on squares for the two largest simulations.
            if n in (100000, 1000000):
                print(
                    f"\nTop 5 landed-on squares for "
                    f"Strategy {strategy}, n = {n:,}:"
                )

                top_five = sorted(
                    range(40),
                    key=lambda i: aggregate_percentages[i],
                    reverse=True
                )[:5]

                for i in top_five:
                    print(
                        f"  {sim.board[i].name}: "
                        f"{aggregate_percentages[i]:.3f}%"
                    )

            # Save the million-turn results for the final A vs. B comparison.
            if n == 1000000:
                final_results[strategy] = aggregate_percentages

    # Summarize run-to-run variation for Strategy A at each n.
    print("\n--- Strategy A Convergence Summary ---")

    for n in n_turns:
        runs = all_results[("A", n)]

        square_ranges = []

        for square_index in range(40):
            values = [
                run[square_index]
                for run in runs
            ]

            square_ranges.append(
                max(values) - min(values)
            )

        largest_range = max(square_ranges)
        largest_index = square_ranges.index(largest_range)

        print(
            f"n = {n:,}: largest run-to-run range = "
            f"{largest_range:.3f} percentage points "
            f"({sim.board[largest_index].name})"
        )

    # Compare the final landing percentages for both strategies.
    if "A" in final_results and "B" in final_results:
        differences = [
            abs(a - b)
            for a, b in zip(
                final_results["A"],
                final_results["B"]
            )
        ]

        print("\n--- Strategy A vs Strategy B ---")

        print(
            f"Largest percentage difference: "
            f"{max(differences):.3f} percentage points"
        )

        # Show which squares had the biggest differences.
        biggest_differences = sorted(
            range(40),
            key=lambda i: differences[i],
            reverse=True
        )[:5]

        print("\nTop 5 differences between strategies:")

        for i in biggest_differences:
            square_name = sim.board[i].name
            a_pct = final_results["A"][i]
            b_pct = final_results["B"][i]

            print(
                f"  {square_name}: "
                f"A = {a_pct:.3f}%, "
                f"B = {b_pct:.3f}%, "
                f"Difference = {differences[i]:.3f}%"
            )

        print(
            "\nCompare these differences to the variation "
            "between runs when discussing convergence."
        )

    print(
        "\nAll 80 simulation datasets successfully "
        "generated and saved to /output_data/"
    )


if __name__ == "__main__":
    run_batch_experiments()
