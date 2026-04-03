import random
import time

class SlotMachine:
    def __init__(self):
        self.symbols = ['🍒', '🍊', '🍋', '🍇', '🔔', '💎', '⭐', '7️⃣']
        self.paytable = {
            '🍒': {3: 5, 2: 2},
            '🍊': {3: 10, 2: 3},
            '🍋': {3: 15, 2: 4},
            '🍇': {3: 20, 2: 5},
            '🔔': {3: 30, 2: 8},
            '💎': {3: 50, 2: 15},
            '⭐': {3: 100, 2: 25},
            '7️⃣': {3: 200, 2: 50}
        }
        self.reels = 3
        self.rows = 3
        self.balance = 100  # Starting balance

    def spin_reels(self):
        """Generate random symbols for all reels"""
        result = []
        for _ in range(self.reels):
            reel = []
            for _ in range(self.rows):
                reel.append(random.choice(self.symbols))
            result.append(reel)
        return result

    def display_reels(self, reels):
        """Display the slot machine reels"""
        print("\n" + "="*30)
        for row in range(self.rows):
            print("  ".join(reel[row] for reel in reels))
        print("="*30)

    def check_wins(self, reels):
        """Check for winning combinations"""
        total_win = 0
        wins = []

        # Check horizontal lines (middle row)
        middle_row = [reel[1] for reel in reels]
        if len(set(middle_row)) == 1:
            symbol = middle_row[0]
            payout = self.paytable[symbol][3]
            total_win += payout
            wins.append(f"3 {symbol}: {payout}")

        # Check for two matching symbols
        for i in range(self.reels - 1):
            if middle_row[i] == middle_row[i+1]:
                symbol = middle_row[i]
                if symbol in self.paytable and 2 in self.paytable[symbol]:
                    payout = self.paytable[symbol][2]
                    total_win += payout
                    wins.append(f"2 {symbol}: {payout}")

        # Check diagonal lines
        # Top-left to bottom-right
        diagonal1 = [reels[i][i] for i in range(self.reels)]
        if len(set(diagonal1)) == 1:
            symbol = diagonal1[0]
            payout = self.paytable[symbol][3]
            total_win += payout
            wins.append(f"Diagonal 3 {symbol}: {payout}")

        # Bottom-left to top-right
        diagonal2 = [reels[i][self.rows-1-i] for i in range(self.reels)]
        if len(set(diagonal2)) == 1:
            symbol = diagonal2[0]
            payout = self.paytable[symbol][3]
            total_win += payout
            wins.append(f"Diagonal 3 {symbol}: {payout}")

        return total_win, wins

    def play_round(self, bet):
        """Play one round of the slot machine"""
        if bet > self.balance:
            print("Insufficient balance!")
            return 0

        self.balance -= bet
        print(f"\nBet: ${bet}")
        print(f"Balance: ${self.balance}")
        print("\nSpinning...")

        # Animate spinning
        for _ in range(3):
            temp_reels = self.spin_reels()
            self.display_reels(temp_reels)
            time.sleep(0.5)

        # Final spin
        final_reels = self.spin_reels()
        self.display_reels(final_reels)

        # Check for wins
        win_amount, win_details = self.check_wins(final_reels)

        if win_amount > 0:
            self.balance += win_amount
            print(f"\n🎉 WINNER! 🎉")
            for win in win_details:
                print(f"  {win}")
            print(f"Total win: ${win_amount}")
        else:
            print("\nNo win this time!")

        print(f"New balance: ${self.balance}")
        return win_amount

def main():
    slot_machine = SlotMachine()

    print("🎰 WELCOME TO THE SLOT MACHINE! 🎰")
    print(f"Starting balance: ${slot_machine.balance}")
    print("\nPaytable:")
    for symbol, payouts in slot_machine.paytable.items():
        print(f"  {symbol}: 3 symbols = ${payouts[3]}, 2 symbols = ${payouts[2]}")

    while slot_machine.balance > 0:
        print(f"\nCurrent balance: ${slot_machine.balance}")

        try:
            bet = int(input("Enter your bet (1-10, or 0 to quit): "))

            if bet == 0:
                break
            elif bet < 1 or bet > 10:
                print("Bet must be between 1 and 10!")
                continue
            elif bet > slot_machine.balance:
                print("You don't have enough money!")
                continue

            slot_machine.play_round(bet)

        except ValueError:
            print("Please enter a valid number!")

    print(f"\nGame over! Final balance: ${slot_machine.balance}")
    if slot_machine.balance > 100:
        print("🎉 You won money! Congratulations!")
    elif slot_machine.balance < 100:
        print("💸 You lost some money. Better luck next time!")
    else:
        print("😐 You broke even!")

if __name__ == "__main__":
    main()