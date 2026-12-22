import random
import time
import json
from pathlib import Path

MIN_TICKET = 10
MAX_TICKET = 100
PRIZE_COINS = 1000
WIDTH = 40
STARTING_BALANCE = 500
TICKET_PRICE = 100
MAX_TICKETS_PER_ROUND = 5
MIN_TICKETS_PER_ROUND = 1


def print_banner(*lines: str) -> None:
    """Print one or more lines centered between two '=' bars."""
    print("=" * WIDTH)
    for line in lines:
        print(line.center(WIDTH))
    print("=" * WIDTH)


def get_player_name() -> str:
    player_name = input("Hey! What's your name? ").strip().title()
    while not player_name.replace(" ", "").isalpha():
        player_name = input("⚠️  Letters only, please. What's your name? ").strip().title()
    return player_name


def has_enough_coins(balance: int) -> bool:
    return balance >= TICKET_PRICE


def pay_for_tickets(ticket_count: int, balance: int) -> int:
    remaining_balance = balance - (TICKET_PRICE * ticket_count)
    return remaining_balance


def ask_ticket_count(balance: int) -> int:
    max_tickets = min(MAX_TICKETS_PER_ROUND, balance // TICKET_PRICE)
    ticket_count = input(f"How many tickets do you want to buy? (1-{max_tickets}): ")
    while (not ticket_count.isdigit()
           or int(ticket_count) < MIN_TICKETS_PER_ROUND
           or int(ticket_count) > max_tickets):
        ticket_count = input(f"Sorry! Please choose 1 to {max_tickets} tickets: ")
    return int(ticket_count)


def ordinal(n: int) -> str:
    if n == 1:
        return "1st"
    elif n == 2:
        return "2nd"
    elif n == 3:
        return "3rd"
    else:
        return f"{n}th"


def get_tickets(name: str, count: int) -> set:
    tickets = set()
    for i in range(1, count + 1):
        ticket = input(f"🎟️ Enter your {ordinal(i)} ticket ({MIN_TICKET}-{MAX_TICKET-1}): ")
        while True:
            if not ticket.isdigit():
                ticket = input(f"⚠️ Numbers only. Pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
            elif int(ticket) < MIN_TICKET or int(ticket) > MAX_TICKET - 1:
                ticket = input(f"⚠️ {ticket} is outside the range. Pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
            elif int(ticket) in tickets:
                ticket = input(f"⚠️ You already picked {ticket}. Choose a different number ({MIN_TICKET}-{MAX_TICKET-1}): ")
            else:
                break
        tickets.add(int(ticket))
    return tickets


def draw_winning_ticket() -> int:
    winning_ticket = random.randrange(MIN_TICKET, MAX_TICKET)
    return winning_ticket


def show_suspense() -> None:
    print("Drawing the winning number", end="", flush=True)
    for _ in range(5):
        time.sleep(0.6)
        print(" .", end="", flush=True)
    print()


def add_prize(balance: int) -> int:
    return PRIZE_COINS + balance


def ask_play_again() -> bool:
    answer = input("Do you want to play again? (y/n): ").strip().lower()
    while answer not in ("y", "yes", "n", "no", "na"):
        answer = input("Sorry! That's not a valid answer. Please type y or n: ").strip().lower()
    return answer in ("y", "yes")


def print_summary(rounds: list) -> None:                      # 1. remove wins and losses
    print_banner("😎 GAME SUMMARY 😎")
    wins = 0                                                   # 2. start a counter
    for game_round in rounds:
        print(f"Round {game_round['round']} : Ticket Numbers: {game_round['tickets']} | Winner: {game_round['winner']} | {game_round['result']}")
        if game_round['result'] == "WON":                      # 3. count while looping
            wins += 1
    losses = len(rounds) - wins                                #    losses = the rest
    print(f"Rounds played: {len(rounds)}")
    print(f"Won: {wins} | Lost: {losses}")
    print("=" * WIDTH)


def format_tickets(tickets: set) -> str:
    text_tickets = []
    for ticket in tickets:
        text_tickets.append(str(ticket))

    return ", ".join(text_tickets)


def save_game(name: str, balance: int, rounds: list) -> None:
    game_data = {
        "player": name,
        "balance": balance,
        "rounds": rounds
    }
    with open("results.json", "w") as file:
        json.dump(game_data, file, indent=2)


def load_game() -> dict:
    with open("results.json", "r") as file:
        data = json.load(file)
    return data


def main() -> None:
    out_of_coins = False
    if Path("results.json").exists():
        data = load_game()
        player_name = data["player"]
        balance = data["balance"]
        print_banner(f"Welcome to the game again {player_name}! 👋")
        if balance == 0:
            balance = STARTING_BALANCE
            print("You were out of coins, here are 500 fresh ones! 🪙")
        round_history = data["rounds"]
        round_number = len(data["rounds"])
    else:    
        print_banner("🎰  WELCOME TO LUCKY DRAW  🎰")
        player_name = get_player_name()
        balance = STARTING_BALANCE
        round_number = 0
        round_history = []
    while True:
        if not has_enough_coins(balance):
            out_of_coins = True
            break
        round_number += 1
        print(f" Round {round_number} ".center(WIDTH, "-"))
        ticket_count = ask_ticket_count(balance)
        balance = pay_for_tickets(ticket_count, balance)
        tickets = get_tickets(player_name, ticket_count)
        winning_ticket = draw_winning_ticket()
        show_suspense()
        if winning_ticket in tickets:
            print(f"🎉 Congratulations {player_name}, you have won {PRIZE_COINS} coins! 🎉")
            balance = add_prize(balance)
            outcome = "WON"
        else:
            print(f"Sorry {player_name}, the winning number is {winning_ticket}. Better luck next time!")
            outcome = "LOST"
        print(f"{player_name} has {balance} coins left.")

        round_history.append({
            "round": round_number,
            "tickets": format_tickets(tickets),
            "winner": winning_ticket,
            "result": outcome
        })

        if has_enough_coins(balance):
            if not ask_play_again():
                break

    save_game(player_name, balance, round_history)
    print_summary(round_history)

    if out_of_coins:
        print_banner(f"You're out of coins, {player_name}! 💸",
                     "Thanks for playing! 👋")
    else:
        print_banner(f"Thanks for playing the game, {player_name}! 👋")


if __name__ == '__main__':
    main()