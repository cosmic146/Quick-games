import random

class Roulette:
    def __init__(self):
        self.balance = 100  # Starting balance
        self.numbers = list(range(0, 37))  # 0-36
        self.red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
        self.black_numbers = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]

    def spin_wheel(self):
        """Spin the roulette wheel and return the winning number"""
        return random.choice(self.numbers)

    def check_win(self, bet_type, bet_value, winning_number):
        """Check if the bet wins and calculate payout"""
        if bet_type == 'number':
            if bet_value == winning_number:
                return 35  # 35:1 payout for straight up
            return 0

        elif bet_type == 'red':
            if winning_number in self.red_numbers:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'black':
            if winning_number in self.black_numbers:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'even':
            if winning_number != 0 and winning_number % 2 == 0:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'odd':
            if winning_number != 0 and winning_number % 2 == 1:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'low':
            if 1 <= winning_number <= 18:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'high':
            if 19 <= winning_number <= 36:
                return 1  # 1:1 payout
            return 0

        elif bet_type == 'dozen1':
            if 1 <= winning_number <= 12:
                return 2  # 2:1 payout
            return 0

        elif bet_type == 'dozen2':
            if 13 <= winning_number <= 24:
                return 2  # 2:1 payout
            return 0

        elif bet_type == 'dozen3':
            if 25 <= winning_number <= 36:
                return 2  # 2:1 payout
            return 0

        elif bet_type == 'column1':
            if winning_number % 3 == 1:
                return 2  # 2:1 payout
            return 0

        elif bet_type == 'column2':
            if winning_number % 3 == 2:
                return 2  # 2:1 payout
            return 0

        elif bet_type == 'column3':
            if winning_number % 3 == 0 and winning_number != 0:
                return 2  # 2:1 payout
            return 0

        return 0

    def display_bet_options(self):
        """Display available betting options"""
        print("\nBetting Options:")
        print("1. Straight Up (pick a number 0-36) - 35:1")
        print("2. Red - 1:1")
        print("3. Black - 1:1")
        print("4. Even - 1:1")
        print("5. Odd - 1:1")
        print("6. Low (1-18) - 1:1")
        print("7. High (19-36) - 1:1")
        print("8. Dozen 1 (1-12) - 2:1")
        print("9. Dozen 2 (13-24) - 2:1")
        print("10. Dozen 3 (25-36) - 2:1")
        print("11. Column 1 - 2:1")
        print("12. Column 2 - 2:1")
        print("13. Column 3 - 2:1")

    def play_round(self):
        """Play one round of roulette"""
        self.display_bet_options()

        try:
            choice = int(input("\nChoose bet type (1-13): "))

            if choice == 1:
                bet_type = 'number'
                bet_value = int(input("Enter number (0-36): "))
                if bet_value < 0 or bet_value > 36:
                    print("Invalid number!")
                    return
            elif choice == 2:
                bet_type = 'red'
                bet_value = None
            elif choice == 3:
                bet_type = 'black'
                bet_value = None
            elif choice == 4:
                bet_type = 'even'
                bet_value = None
            elif choice == 5:
                bet_type = 'odd'
                bet_value = None
            elif choice == 6:
                bet_type = 'low'
                bet_value = None
            elif choice == 7:
                bet_type = 'high'
                bet_value = None
            elif choice == 8:
                bet_type = 'dozen1'
                bet_value = None
            elif choice == 9:
                bet_type = 'dozen2'
                bet_value = None
            elif choice == 10:
                bet_type = 'dozen3'
                bet_value = None
            elif choice == 11:
                bet_type = 'column1'
                bet_value = None
            elif choice == 12:
                bet_type = 'column2'
                bet_value = None
            elif choice == 13:
                bet_type = 'column3'
                bet_value = None
            else:
                print("Invalid choice!")
                return

            bet_amount = int(input("Enter bet amount: "))
            if bet_amount < 1 or bet_amount > self.balance:
                print("Invalid bet amount!")
                return

            self.balance -= bet_amount

            print(f"\nSpinning the wheel...")
            winning_number = self.spin_wheel()

            color = "RED" if winning_number in self.red_numbers else "BLACK" if winning_number in self.black_numbers else "GREEN"

            print(f"The ball landed on: {winning_number} ({color})")

            multiplier = self.check_win(bet_type, bet_value, winning_number)

            if multiplier > 0:
                win_amount = bet_amount * multiplier
                self.balance += win_amount
                print(f"🎉 You win! Payout: ${win_amount} ({multiplier}:1)")
            else:
                print("❌ You lose!")

            print(f"Balance: ${self.balance}")

        except ValueError:
            print("Please enter valid numbers!")

def main():
    roulette = Roulette()

    print("🎰 WELCOME TO ROULETTE! 🎰")
    print(f"Starting balance: ${roulette.balance}")

    while roulette.balance > 0:
        print(f"\nCurrent balance: ${roulette.balance}")
        play = input("Press Enter to play or 'q' to quit: ").lower()
        if play == 'q':
            break

        roulette.play_round()

    print(f"\nGame over! Final balance: ${roulette.balance}")
    if roulette.balance > 100:
        print("🎉 You won money! Congratulations!")
    elif roulette.balance < 100:
        print("💸 You lost some money. Better luck next time!")
    else:
        print("😐 You broke even!")

if __name__ == "__main__":
    main()