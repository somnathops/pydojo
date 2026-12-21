import random
import time

MIN_TICKET = 10
MAX_TICKET = 100
PRIZE_COINS = 1000
WIDTH = 40
STARTING_BALANCE = 500
TICKET_PRICE = 100
MAX_NO_OF_TICKET_PER_USER = 5
MIN_NO_OF_TICKET_PER_USER = 1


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


def pay_for_the_ticket(no_of_tickets:int, balance:int) -> int:
    remaining_balance = balance - (TICKET_PRICE*no_of_tickets)
    return remaining_balance



def buy_no_of_tickets(balence: int) -> int:
    max_tickets = min(MAX_NO_OF_TICKET_PER_USER, balence//TICKET_PRICE)
    user_tickets = input(f"How many tickets you wanted to buy? between 1 - {max_tickets} : ")
    while (not user_tickets.isdigit() 
           or int(user_tickets) < MIN_NO_OF_TICKET_PER_USER 
           or int(user_tickets) > max_tickets):
        user_tickets = input(f"Sorry! Please choose 1 to {max_tickets} tickets: ")
    return int(user_tickets)


def ordinal(n: int) -> str:
    if n == 1 :
        return "1st"
    elif n == 2:
        return "2nd"
    elif n == 3:
        return "3rd"
    else:
        return f"{n}th" 


def get_tickets(name:str, count:int) -> set:
    tickets = set()
    for i in range(1, count+1):
        ticket = input(f"🎟️ Enter your {ordinal(i)} ticket between ({MIN_TICKET}-{MAX_TICKET-1}): ")
        while True:
            if not ticket.isdigit():
                ticket = input(f"⚠️ Numbers only, pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
            elif int(ticket) < MIN_TICKET or int(ticket) > MAX_TICKET - 1 :
                ticket = input(f"⚠️ {ticket} is outside the range. Pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
            elif int(ticket) in tickets:
                ticket = input(f"⚠️ You already picked {ticket}. Choose a different number between ({MIN_TICKET}-{MAX_TICKET-1}): ")
            else:
                break
        tickets.add(int(ticket))
    return tickets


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


def print_summary(results: list, won: int, loss: int ) -> None:
    print_banner("😎 GAME SUMMARY 😎")
    for result in results:
        print(f"Round {result['round']} : Ticket Numbers: {result['tickets']} | Winner: {result['winner']} | {result['result']}")
    print(f"Rounds played: {len(results)}")
    print(f"Won: {won} | Lost: {loss}")
    print("=" * WIDTH)


def format_tickets(tickets: list) -> str:
    text_tickets = []
    for text in tickets:
        text_tickets.append(str(text))

    return ", ".join(text_tickets)



def main() -> None:
    print_banner("🎰  WELCOME TO LUCKY DRAW  🎰")                                   
    user_name = get_user()
    user_balence = STARTING_BALANCE
    round_number = 0
    out_of_coins = False
    results = []
    win_counter = 0
    loss_counter = 0                                                          
    while True:
        if not has_enough_coins(user_balence):
            out_of_coins = True
            break 
        round_number += 1                                                         
        print(f" Round {round_number} ".center(WIDTH, "-"))  
        no_of_ticket = buy_no_of_tickets(user_balence)
        user_balence = pay_for_the_ticket(no_of_ticket, user_balence)
        user_tickets = get_tickets (user_name, no_of_ticket)
        winner_ticket_id = lottery_game()
        show_suspense()                                                            
        if winner_ticket_id in user_tickets:
            print(f"🎉 Congratulations {user_name}, you have won {PRIZE_COINS} coins! 🎉")
            user_balence = add_prize(user_balence)
            outcome = "WON"
            win_counter += 1
        else:
            print(f"Sorry {user_name}, the winning number is {winner_ticket_id}. Better luck next time!!")
            outcome = "LOST"
            loss_counter += + 1
        print(f"{user_name} has {user_balence} coins left.")


        results.append({
            "round" : round_number, 
            "tickets": format_tickets(user_tickets), 
            "winner": winner_ticket_id, 
            "result": outcome
            })


        if has_enough_coins(user_balence):
            if not ask_play_again():
                break

    print_summary(results, win_counter, loss_counter)
    
    if out_of_coins:
        print_banner(f"You're out of coins, {user_name}! 💸",
                     f"Thanks for playing! 👋")
    else:
        print_banner(f"Thanks for playing the game, {user_name}! 👋")  


if __name__ == '__main__':
    main()