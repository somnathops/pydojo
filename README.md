# 🎰 Lucky Draw

A terminal lottery game written in Python, built step by step as a hands-on way to learn the language properly.

Players start with a wallet of virtual coins, buy lottery tickets, and win coins when one of their tickets matches the draw. No real money is involved.

This is the first stage of a bigger learning project: the game will grow into a backend platform with an API, a database and distributed components, deployed on Kubernetes.

## How to play

```bash
python3 app.py
```

1. Enter your name
2. Each round, choose how many tickets to buy (up to 5, and only as many as you can afford)
3. Pick a number for each ticket, between 10 and 99
4. Watch the draw. If any of your tickets matches the winning number, you win the prize
5. Play another round, or stop. The game also ends when you run out of coins.

At the end, you get a summary of every round, and the game is saved to a file.

## Game rules

| Rule | Value |
|---|---|
| Starting coins | 500 |
| Price per ticket | 100 |
| Prize for a winning round | 1000 |
| Ticket numbers | 10 to 99 |
| Tickets per round | 1 to 5 |

## Features

- **Input checks everywhere:** names must be letters, ticket numbers must be in range, and the game asks again instead of crashing on bad input
- **Coin wallet:** tickets cost coins, wins add coins, and you can never spend more than you have
- **Multiple tickets per round:** more tickets give better odds, but cost more
- **No duplicate tickets:** the same number can't be picked twice in one round
- **Suspense:** the winning number is revealed after a short animated pause
- **Two endings:** quit whenever you like, or play until your coins run out
- **Game summary:** every round with its tickets, the winning number and the result, plus total wins and losses
- **Saved results:** the player, final balance and full round history are written to `results.json`

## Example

```
========================================
      🎰  WELCOME TO LUCKY DRAW  🎰
========================================
Hey! What's your name? ravi
--------------- Round 1 ----------------
How many tickets do you want to buy? (1-5): 2
🎟️ Enter your 1st ticket (10-99): 12
🎟️ Enter your 2nd ticket (10-99): 34
Drawing the winning number . . . . .
Sorry Ravi, the winning number is 47. Better luck next time!
Ravi has 300 coins left.
Do you want to play again? (y/n): n
========================================
            😎 GAME SUMMARY 😎
========================================
Round 1 : Ticket Numbers: 34, 12 | Winner: 47 | LOST
Rounds played: 1
Won: 0 | Lost: 1
========================================
```

## What I learned building it

- Variables, conditions and loops
- Validating user input and handling every case, not just the happy path
- Splitting a program into small functions with one job each
- Constants vs values that change while the program runs
- Lists, sets and dictionaries, and when to use each
- Turning raw data into a readable summary
- Saving data to a JSON file
- Reading error messages and debugging
- Working with Git branches for each feature

## What's next

- Load a saved game so coins and history carry over between runs
- Settings from environment variables, logging and automated tests
- Turn the game into a backend API with a database
- Add distributed components (cache, message queue, background workers)
- Run it all with Docker and Kubernetes, with monitoring and CI/CD