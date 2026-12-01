
from game_runner import play_game

def choose_setting(agent):

    if agent == "Alpha-Beta":
        options = [2, 6, 10]
        print("Available depths:", options)

    else:
        options = [100, 1000, 2000]
        print("Available simulations:", options)

    while True:
        try:
            setting = int(input("Choose setting: "))

            if setting in options:
                return setting

            print("Invalid setting. Try again.")

        except ValueError:
            print("Please enter a number.")


def main():

    while True:

        print("\n===== CONNECT FOUR =====")
        print("1. Human vs Alpha-Beta")
        print("2. Human vs MCTS")
        print("3. Alpha-Beta vs Alpha-Beta")
        print("4. MCTS vs MCTS")
        print("5. Alpha-Beta vs MCTS")
        print("6. MCTS vs Alpha-Beta")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            yellow_agent = "Human"
            red_agent = "Alpha-Beta"

        elif choice == "2":
            yellow_agent = "Human"
            red_agent = "MCTS"

        elif choice == "3":
            yellow_agent = "Alpha-Beta"
            red_agent = "Alpha-Beta"

        elif choice == "4":
            yellow_agent = "MCTS"
            red_agent = "MCTS"

        elif choice == "5":
            yellow_agent = "Alpha-Beta"
            red_agent = "MCTS"

        elif choice == "6":
            yellow_agent = "MCTS"
            red_agent = "Alpha-Beta"

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        yellow_setting = 0

        if yellow_agent != "Human":
            print("\nYellow player settings:")
            yellow_setting = choose_setting(yellow_agent)

        print("\nRed player settings:")
        red_setting = choose_setting(red_agent)

        play_game(
            yellow_agent,
            red_agent,
            yellow_setting,
            red_setting
        )


if __name__ == "__main__":
    main()
