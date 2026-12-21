# import random
# import time

MIN_TICKET = 10
MAX_TICKET = 100

# def lottery_game(user_name: str, user_ticket_id: int) -> str:
#     generated_ticket_id = random.randrange(MIN_TICKET, MAX_TICKET)
#     if user_ticket_id == generated_ticket_id:
#         return f"Congratulations {user_name}, you won 1cr rupees."
#     else:
#         return f"Sorry {user_name}! The winning number was {generated_ticket_id}, better luck next time."

# if __name__ == '__main__':
#     name = input("Hey! What's your name? ").strip().title()
#     while not name.replace(" ", "").isalpha():
#         print("Please enter a valid name (letters only).")
#         name = input("Hey! What's your name? ").strip().title()

#     while True:
#         user_ticket = input(f"Pick a number between {MIN_TICKET} - {MAX_TICKET-1}: ")
#         while (not user_ticket.isdigit() or int(user_ticket) < MIN_TICKET or int(user_ticket) > MAX_TICKET - 1):
#             print(f"Sorry ticket number is not valid, it should be in between {MIN_TICKET} - {MAX_TICKET-1}")
#             user_ticket = input(f"Pick a number between {MIN_TICKET} - {MAX_TICKET-1}: ")
            
#         user_ticket = int(user_ticket)
#         print(f"Ticket id {user_ticket} is valid, wait for the result")
#         print("Loading...")
#         time.sleep(5)
#         result = lottery_game(name, user_ticket)
#         print(result)

#         user_option = input("You wanted to play again(y/n): ").strip().lower()
#         while user_option not in ("y", "yes", "n", "no"):
#             print("Please try y or n")
#             user_option = input("You wanted to play again(y/n): ").strip().lower()
#         if user_option in ("n", "no"):
#             break

#     print(f"Thanks for playing the game {name}")                   
     
# def ordinal(n: int) -> str:
#     if n == 1 :
#         return "1st"
#     elif n == 2:
#         return "2nd"
#     elif n == 3:
#         return "3rd"
#     else:
#         return f"{n}th" 


# def get_tickets(name:str, count:int) -> set:
#     tickets = set()
#     for i in range(1, count+1):
#         ticket = input(f"🎟️ Enter your {ordinal(i)} ticket between ({MIN_TICKET}-{MAX_TICKET-1}): ")
#         while True:
#             if not ticket.isdigit():
#                 ticket = input(f"⚠️ Numbers only, pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
#             elif int(ticket) < MIN_TICKET or int(ticket) > MAX_TICKET - 1 :
#                 ticket = input(f"⚠️ {ticket} is outside the range. Pick your {ordinal(i)} number from {MIN_TICKET} to {MAX_TICKET-1}: ")
#             elif int(ticket) in tickets:
#                 ticket = input(f"⚠️ You already picked {ticket}. Choose a different number between ({MIN_TICKET}-{MAX_TICKET-1}): ")
#             else:
#                 break
#         tickets.add(int(ticket))
#     return tickets

# print(get_tickets("Akash", 3))

import json

contact = {
    "name": "Priya",
    "city": "Pune",
    "hobbies": ["Badminton", "Cricket"]
}

with open("contact.json", "w") as file:
    contact['city'] = "Kolkata"
    json.dump(contact, file, indent=2)
print("Saved")

# contact['city'] = "Kolkata"
# print(contact)

with open("contact.json", "r") as file:
    loaded = json.load(file)

print(loaded)
print(loaded["city"])
print(type(loaded))