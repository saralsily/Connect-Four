
import csv
import time
import random
import multiprocessing as mp

from pathlib import Path
from queue import Empty
from game_runner import play_game, TIME_LIMIT


MATCHES = [
    ("Alpha-Beta", "MCTS", 10, 2000),
    ("MCTS", "Alpha-Beta", 2000, 10)
]


def run_match(match, seed, queue):
    random.seed(seed)
    result = play_game(*match)
    queue.put(result)


def run_experiments():

    Path("results").mkdir(exist_ok=True)

    fieldnames = [
        "match",
        "yellow_agent",
        "red_agent",
        "yellow_setting",
        "red_setting",
        "result",
        "winner",
        "moves",
        "game_time",
        "seed",
        "notes"
    ]

    with open("results/final_results.csv", "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for index, match in enumerate(MATCHES, start=1):

            print(f"\n===== Match {index} =====")

            seed = 42 + index
            queue = mp.Queue()

            process = mp.Process(
                target=run_match,
                args=(match, seed, queue)
            )

            start = time.perf_counter()

            process.start()
            process.join(TIME_LIMIT)

            if process.is_alive():
                process.terminate()
                process.join()
                status = "timeout"

            elif process.exitcode != 0:
                status = "error"

            else:
                status = "completed"

            if status == "completed":
                try:
                    result = queue.get(timeout=2)

                    if result["result"] == "timeout":
                        result["notes"] = "Time limit reached"
                    else:
                        result["notes"] = "Completed successfully"

                except Empty:
                    status = "error"

            if status != "completed":
                result = {
                    "yellow_agent": match[0],
                    "red_agent": match[1],
                    "yellow_setting": match[2],
                    "red_setting": match[3],
                    "result": status,
                    "winner": "",
                    "moves": "",
                    "game_time": round(
                        time.perf_counter() - start, 4
                    ),
                    "notes": "Match stopped: " + status
                }

            result["match"] = index
            result["seed"] = seed

            writer.writerow(result)
            file.flush()

            queue.close()

            print("Match result:", result)

    print("\nAll experiments completed.")
    print("Results saved to results/final_results.csv")


if __name__ == "__main__":
    run_experiments()
