"""
Slot Machine Game

A terminal-based slot machine simulator where players can deposit money,
place bets on multiple lines, and win based on matching symbols.
"""

import random 

# Game configuration
MAX_LINES = 3  # Maximum number of lines a player can bet on
MAX_BET = 100  # Maximum bet per line
MIN_BET = 1    # Minimum bet per line

# Slot grid dimensions
ROWS = 3
COLS = 3

# Symbol distribution - represents how many of each symbol appear in the pool
symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

# Payout multipliers for each symbol
symbol_value = {
    "A": 5,  # Rarest symbol, highest payout
    "B": 4,
    "C": 3,
    "D": 2   # Most common symbol, lowest payout
}

def get_slot_machine_spin(rows, cols, symbols):
    """Generate the slot machine symbols for a spin.
    
    Creates a random grid of symbols without replacement per column,
    ensuring each symbol appears at most once per column.
    """
    all_symbols = []

    # Build a pool of symbols based on their frequency
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]  # Copy for sampling without replacement

        # Pick random symbols without replacement for each row
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns

def print_slot_machine(columns):
    """Display the slot machine grid in a readable format.
    
    Transposes columns to rows for printing, showing the slot machine view.
    Example output:
      C | C | C
      C | D | A
      D | D | B
    """
    for row in range(len(columns[0])):
        for i, col in enumerate(columns):
            print(col[row], end=" | " if i != len(columns) - 1 else "")
        print()

def check_winnings(columns, lines, bet, values):
    """Calculate winnings based on matching symbols across active lines.
    
    A win occurs when all symbols in a line are identical.
    Returns the total winnings and list of winning line numbers.
    """
    winnings = 0
    winning_lines = []
    
    for line in range(lines):
        symbol = columns[0][line]  # Get the first symbol in the line
        
        # Check if all symbols in this line match the first symbol
        for column in columns:
            sym_to_check = column[line]
            if symbol != sym_to_check:
                break
        else:
            # All symbols matched - calculate payout
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)

    return winnings, winning_lines

def get_deposit():
    """Prompt the user to enter their initial deposit amount.
    
    Validates input to ensure a positive integer is provided.
    """
    while True:
        amount = input("How much money would you like to deposit? $")

        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")
        
    return amount

def get_number_of_lines():
    """Prompt the user to select the number of lines to bet on.
    
    Must be between 1 and MAX_LINES (inclusive).
    """
    while True:
        lines = input(f"Enter the number of lines to bet on (1 - {MAX_LINES})? : ")

        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a valid number.")
        
    return lines

def get_bet():
    """Prompt the user to enter their bet per line.
    
    Must be between MIN_BET and MAX_BET (inclusive).
    """
    while True:
        amount = input(f"How much would you like to bet on each line? $")

        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} - ${MAX_BET}.")
        else:
            print("Please enter a valid number.")
        
    return amount
    
def spin(balance):
    """Execute a single slot machine spin.
    
    Gets user's line and bet selections, spins the machine,
    checks for winnings, and returns the net result (winnings - cost).
    """
    lines = get_number_of_lines()

    # Ensure the player has sufficient balance for their bet
    while True:
        bet = get_bet()
        total_bet = bet * lines

        if total_bet > balance:
            print(f"You do not have enough money to bet that amount, your current balance is: ${balance}.")
        else: 
            break

    print(f"You're betting: ${bet} on {lines} lines. Total bet is equal to: ${total_bet}.")

    # Generate and display the spin results
    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)

    # Calculate winnings
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)

    print(f"You won ${winnings}!")
    print(f"You won on lines", *winning_lines)

    # Return net gain/loss (negative if loss)
    return winnings - total_bet

def main():
    """Main game loop.
    
    Prompts for initial deposit and allows the player to spin repeatedly
    until they choose to quit (pressing 'q').
    """
    balance = get_deposit()
    
    while True:
        print(f"Current balance is ${balance}")
        continue_play = input("Press enter to PLAY (q to quit).")

        if continue_play == "q":
            break
        
        # Update balance with spin result (net gain/loss)
        balance += spin(balance)

    print(f"You are left with '${balance}'")


if __name__ == "__main__":
    main()