MIN_TICKET = 10
MAX_TICKET = 100
PRIZE_COINS = 1000
WIDTH = 40
STARTING_BALANCE = 500
TICKET_PRICE = 100

def ordinal(n: int) -> str:
    if n == 1 :
        return "1st"
    elif n == 2:
        return "2nd"
    elif n == 3:
        return "3rd"
    else:
        return f"{n}th" 


def get_tickets(name:str, count:int) -> list:
    tickets = []
    for i in range(1, count+1):
        ticket = input(f"🎟️ Enter your {ordinal(i)} ticket between ({MIN_TICKET}-{MAX_TICKET-1}) : ")
        while (not ticket.isdigit()
               or int(ticket) < MIN_TICKET
               or int(ticket) > MAX_TICKET - 1):
            ticket = input(f"⚠️  Sorry {name}! Not valid. Enter your {ordinal(i)} ticket again: ")
        tickets.append(int(ticket))
    return tickets


# print(get_ticket("Akash", 5))
        




# def get_tickets(name:str, count:int) -> list:
#     tickets = []
#     count = int(input("How many tickets you wanted to buy? "))
#     for ticket in range(count):
#         ticket = get_ticket(name, count)
#         tickets.append(ticket)
#     return tickets


# print(get_tickets("Akash", 3))