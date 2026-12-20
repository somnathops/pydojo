import random
import time

MIN_TICKET = 10
MAX_TICKET = 100
PRIZE_COINS = 1000
WIDTH = 40
STARTING_BALANCE = 500
TICKET_PRICE = 100

def print_banner(*lines: str) -> None:
    """Print one or more lines centered between two '=' bars."""
    print("=" * WIDTH)
    for line in lines:
        print(line.center(WIDTH))
    print("=" * WIDTH)


def get_user() -> str:
    user_name = input("Hey! What's you name? ").strip().title()
    while not user_name.replace(" ", "").isalpha():
        user_name = input("⚠️  Letters only, please. What's your name? ").strip().title()
    return user_name

def has_enough_coins(coins: int) -> bool:
    return coins >= TICKET_PRICE


def pay_for_the_ticket(balance) -> int:
    remaining_balance = balance - TICKET_PRICE
    return remaining_balance


def get_ticket(name:str) -> int:
    user_ticket = input(f"🎟️  Pick your ticket {MIN_TICKET} - {MAX_TICKET-1} : ")
    
    while (not user_ticket.isdigit() or int(user_ticket) < MIN_TICKET or int(user_ticket) > MAX_TICKET-1): 
        user_ticket = input(f"⚠️ Sorry {name}! Your ticket is not valid, please re-enter the ticket no. again: ")
    return int(user_ticket)


def lottery_game() -> int:
    winner_ticket = random.randrange(MIN_TICKET, MAX_TICKET)
    return winner_ticket


def show_suspense() -> None:
    print("Drawing the winning number", end="", flush=True)
    for _ in range(5):
        time.sleep(0.6)
        print(" .", end="", flush=True)
    print()

def add_prize(balance: int) -> int:
    return PRIZE_COINS + balance


def ask_play_again() -> bool:
    user_option = input("Do you wanted to play again (y/n)? ").strip().lower()
    while user_option not in ("y", "yes", "n", "no", "na"):
        user_option = input ("Sorry! your response is not valid, y or n: ").strip().lower()
    return user_option in ('y', 'yes')

def print_summary(results: list) -> None:
    print_banner("😎 GAME SUMMARY 😎")
    for result in results:
        print(result)
    print(f"Rounds played: {len(results)}")
    print("=" * WIDTH)


def main() -> None:
    print_banner("🎰  WELCOME TO LUCKY DRAW  🎰")                                   
    user_name = get_user()
    user_balence = STARTING_BALANCE
    round_number = 0
    out_of_coins = False
    results = []                                                            
    while True:
        if not has_enough_coins(user_balence):
            out_of_coins = True
            break 
        round_number += 1                                                         
        print(f" Round {round_number} ".center(WIDTH, "-"))  
        user_balence = pay_for_the_ticket(user_balence)                     
        user_ticket_id = get_ticket(user_name)
        winner_ticket_id = lottery_game()
        show_suspense()                                                            
        if user_ticket_id == winner_ticket_id:
            print(f"🎉 Congratulations {user_name}, you have won {PRIZE_COINS} coins! 🎉")
            user_balence = add_prize(user_balence)
            outcome = "WON"
        else:
            print(f"Sorry {user_name}, the winning number is {winner_ticket_id}. Better luck next time!!")
            outcome = "LOST"
        print(f"{user_name} has {user_balence} coins left.")
        results.append(f"Round {round_number} : Ticket {user_ticket_id} | Winner {winner_ticket_id} | {outcome}")
        if has_enough_coins(user_balence):
            if not ask_play_again():
                break

    print_summary(results)
    
    if out_of_coins:
        print_banner(f"You're out of coins, {user_name}! 💸",
                     f"Thanks for playing! 👋")
    else:
        print_banner(f"Thanks for playing the game, {user_name}! 👋")  


if __name__ == '__main__':
    main()