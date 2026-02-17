"""
CP3639 2025-2 Assignment 2
Risky Business
Student Name: Rita Huynh
Date started: 05/08/2025

Risky Business is a game that's totally not about gambling… but rather about risking digital "cash" to
win or lose based on random chance


Pseudocode:
    CONSERVATIVE_CHANCE = 68
    AGGRESSIVE_CHANCE = 42
    CRAZY_CHANCE = 7

    CONSERVATIVE_REWARD = 24
    AGGRESSIVE_REWARD = 64
    CRAZY_REWARD = 144

    STARTING_BALANCE = 1248.48

     function main()
        display welcome message
        balance = STARTING_BALANCE
        results = empty list

        display menu options
        get user menu_choice

        while menu_choice != "q"
            if menu_choice == "p"
                if balance <= 0
                    display "You have no $$$.."
                else
                    call play_game(balance)
                    update balance += result
                    append result TO results

            else if menu_choice == "i"
                display_instructions()
            else if menu_choice == "d"
                if results is empty
                    display "No risks taken yet"
                else
                    display_report(STARTING_BALANCE, results)
            else if menu_choice == "s"
                if results is empty
                    display "No statistics"
                else
                    show_statistics(results)
            else
                 "Invalid choice"
            display menu again
            get user menu_choice

        display summary of results
        display_report(STARTING_BALANCE, results)

        get save_choice
        if save_choice == "n":
             print("Thank you for playing Risky Business.")
        else:
            save_results_to_file(results) to save file
            print("Results saved.\nThank you for playing Risky Business.")

    function get_valid_risk_amount(balance)
        get amount risk
        while amount > balance or amount <= 0
            display error
            get amount risk
        return amount

    function play_game(balance)
        get_valid_risk_amount(balance)
        risk_type = empty

        while risk_type not in ["c", "a", "z"]
            get risk_type
            if risk_type == "c"
                 chance = CONSERVATIVE_CHANCE
                 reward = CONSERVATIVE_REWARD
            else if risk_type == "a"
                 chance = AGGRESSIVE_CHANCE
                 reward = AGGRESSIVE_REWARD
            else if risk_type == "z"
                 chance = CRAZY_CHANCE
                 reward = CRAZY_REWARD
            else
                display invalid option message

        GENERATE random number between 0 and 100 → random_risk

        if random_risk < chance
            win_amount = amount * (reward / 100)
            display winning message
            return win_amount
        else
            display losing message
            return -amount

"""

import random

CONSERVATIVE_CHANCE = 68
AGGRESSIVE_CHANCE = 42
CRAZY_CHANCE = 7

CONSERVATIVE_REWARD = 24
AGGRESSIVE_REWARD = 64
CRAZY_REWARD = 144

STARTING_BALANCE = 1248.48
RESULTS_FILE = "results.txt"
MENU_PROMPT = "(P)lay (I)nstructions (D)isplay Report   (S)tatistics (Q)uit"


def main():
    """ Handles the menu system, game logic, and user interaction if they want to save file or not"""
    print("Welcome to Risky Business")
    balance = STARTING_BALANCE
    results = []

    print(MENU_PROMPT)
    menu_choice = input("Choose: ").lower()

    while menu_choice != "q":
        if menu_choice == "p":
            if round(balance, 2) <= 0:
                print("You have no $$$... time to quit!")
            else:
                result = play_game(balance)
                balance += result
                results.append(result)

        elif menu_choice == "i":
            display_instructions()

        elif menu_choice == "d":
            if len(results) == 0:
                print("No risks taken yet. Get started...")
            else:
                display_report(STARTING_BALANCE, results)

        elif menu_choice == "s":
            if len(results) == 0:
                print("No risks taken, so there are no statistics.")
            else:
                show_statistics(results)

        else:
            print("Invalid choice")
        print(MENU_PROMPT)
        menu_choice = input("Choose: ").lower()

    print(f"Summary of your {len(results)} turns:")
    display_report(STARTING_BALANCE, results)

    # ask user if they want to save the file or not
    save_choice = input("Save your results to a file? (Y)es or (N)o? ").lower()
    if save_choice == "n":
        print("Thank you for playing Risky Business.")
    else:
        save_results_to_file(results)
        print("Results saved.\nThank you for playing Risky Business.")


def get_valid_risk_amount(balance):
    """ Returns a valid risk amount (greater than 0 and not more than balance)."""
    amount_risk = float(input(f"Enter amount to risk, up to ${balance:.2f}: $"))
    while amount_risk > balance or amount_risk <= 0:
        print("You can't risk that amount!")
        amount_risk = float(input(f"Enter amount to risk, up to ${balance:.2f}: $"))
    return amount_risk


def play_game(balance):
    """allowing the player to choose a risk type and determining the outcome based on random chance
    The result of the game positive if won, negative if lost"""
    chance = 0
    reward = 0

    amount = get_valid_risk_amount(balance)

    risk_type = ""
    while risk_type not in ["c", "a", "z"]:
        risk_type = input("(C)onservative, (A)ggressive, Cra(Z)y: ").lower()
        if risk_type == "c":
            chance = CONSERVATIVE_CHANCE
            reward = CONSERVATIVE_REWARD

        elif risk_type == "a":
            chance = AGGRESSIVE_CHANCE
            reward = AGGRESSIVE_REWARD

        elif risk_type == "z":
            chance = CRAZY_CHANCE
            reward = CRAZY_REWARD
        else:
            print("Please choose from the available options.")

    random_risk = random.randint(0, 100)
    # print(f"(Debug) Random number: {random_risk}")

    if random_risk < chance:
        win_amount = round(amount * (reward / 100), 2)
        print(f"Congratulations! You earned ${win_amount:.2f}")
        return win_amount
    else:
        print(f"You lost ${amount:.2f}")
        return -amount


def display_instructions():
    """Display the rules of the game"""
    print("Risky Business"
          "\nEach turn, you can risk some of your cash to try and win a reward."
          "\nYou can choose a risk level:"
          "\n- conservative (68% chance for a +24% reward)"
          "\n- aggressive (42% chance for a +64% reward)"
          "\n- crazy (7% chance for a +144% reward)"
          "\nIf your risk-taking doesn't pay off, you lose the amount you choose to risk."
          "\nRisky Business.You win some. You lose more.")


def display_report(starting_balance, results):
    """Displays a detailed report of all game results."""

    current_balance = starting_balance
    print("\nRisky Results Report:")
    print(f"Starting balance: ${starting_balance:.2f}")
    for result in results:
        current_balance += result
        print(f"$ {result:.2f}  ->  $   {current_balance:.2f}")
    print(f"Current balance:${current_balance:.2f}")


def show_statistics(results):
    """Calculates and shows the best/worst outcomes, number of wins and losses, and their percentages."""
    if len(results) == 0:
        print("No risks taken, so there are no statistics.")
        return
    best_result = max(results)
    worst_result = min(results)

    total_wins = 0
    total_losses = 0

    # Loop through each item in the list to count how many wins and losses there are.
    for i in results:
        if i > 0:
            total_wins += 1
        else:
            total_losses += 1
    total = len(results)
    print(f"Best result : ${best_result:.2f}")
    print(f"Worst result: ${worst_result:.2f}")
    print(f"{total_wins / total * 100:.1f}% ({total_wins}/{total}) of your turns were gains")
    print(f"{total_losses / total * 100:.1f}% ({total_losses}/{total}) of your turns were losses")


def save_results_to_file(results):
    """Saves all game results to a file (results.txt)."""
    file_out = open(RESULTS_FILE, "w")
    for result in results:
        print(result, file=file_out)
    file_out.close()

main()
