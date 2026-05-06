# ============================================================
#   🏧  ATM Simulator — Python Console Application
# ============================================================

# ── Account Data ─────────────────────────────────────────────
accounts = {
    "1234": {
        "name": "Alex Kumar",
        "balance": 5280.00,
        "transactions": [
            "Deposit     +₹1000.00",
            "Withdrawal  -₹200.00",
            "Deposit     +₹500.00",
        ],
    },
    "0000": {
        "name": "Sam Patel",
        "balance": 12450.50,
        "transactions": [
            "Deposit     +₹5000.00",
            "Withdrawal  -₹550.00",
        ],
    },
}

current_pin = None   # holds the logged-in user's PIN


# ── Helper / UI ───────────────────────────────────────────────
def clear_screen():
    print("\n" * 3)


def print_header():
    print("=" * 42)
    print("          🏧  SecureBank ATM")
    print("=" * 42)


def print_footer():
    print("=" * 42)


def press_enter():
    input("\n  Press Enter to continue...")


# ── Core Functions ────────────────────────────────────────────
def login():
    """Prompt for PIN and authenticate the user."""
    global current_pin
    clear_screen()
    print_header()
    print("  Welcome! Please enter your 4-digit PIN.")
    print_footer()

    attempts = 3
    while attempts > 0:
        pin = input(f"\n  PIN ({attempts} attempt(s) left): ").strip()

        if pin in accounts:
            current_pin = pin
            print(f"\n  ✅  Hello, {accounts[pin]['name']}!")
            press_enter()
            return True
        else:
            attempts -= 1
            print("  ❌  Incorrect PIN. Try again.")

    print("\n  🔒  Card blocked. Too many wrong attempts.")
    return False


def check_balance():
    """Display the current account balance."""
    acc = accounts[current_pin]
    clear_screen()
    print_header()
    print(f"  Account Holder : {acc['name']}")
    print(f"  Available Bal  : ₹{acc['balance']:,.2f}")
    print_footer()
    press_enter()


def deposit():
    """Accept a deposit amount and update the balance."""
    acc = accounts[current_pin]
    clear_screen()
    print_header()
    print("  💰  DEPOSIT")
    print_footer()

    try:
        amount = float(input("\n  Enter deposit amount ₹: "))
        if amount <= 0:
            print("  ⚠️  Amount must be greater than zero.")
        else:
            acc["balance"] += amount
            acc["transactions"].insert(0, f"Deposit     +₹{amount:,.2f}")
            print(f"\n  ✅  ₹{amount:,.2f} deposited successfully!")
            print(f"  💳  New Balance: ₹{acc['balance']:,.2f}")
    except ValueError:
        print("  ⚠️  Invalid input. Please enter a number.")

    press_enter()


def withdraw():
    """Deduct an amount after validating sufficient funds."""
    acc = accounts[current_pin]
    clear_screen()
    print_header()
    print("  💸  WITHDRAWAL")
    print_footer()
    print(f"  Current Balance: ₹{acc['balance']:,.2f}")

    try:
        amount = float(input("\n  Enter withdrawal amount ₹: "))
        if amount <= 0:
            print("  ⚠️  Amount must be greater than zero.")
        elif amount > acc["balance"]:
            print("  ❌  Insufficient funds!")
            print(f"      Available: ₹{acc['balance']:,.2f}")
        else:
            acc["balance"] -= amount
            acc["transactions"].insert(0, f"Withdrawal  -₹{amount:,.2f}")
            print(f"\n  ✅  ₹{amount:,.2f} dispensed. Please collect cash.")
            print(f"  💳  Remaining Balance: ₹{acc['balance']:,.2f}")
    except ValueError:
        print("  ⚠️  Invalid input. Please enter a number.")

    press_enter()


def transaction_history():
    """Show the last 5 transactions."""
    acc = accounts[current_pin]
    clear_screen()
    print_header()
    print("  📋  RECENT TRANSACTIONS")
    print_footer()

    history = acc["transactions"][:5]
    if not history:
        print("  No transactions found.")
    else:
        for i, tx in enumerate(history, 1):
            print(f"  {i}. {tx}")

    print_footer()
    press_enter()


def logout():
    """Log the user out and reset session."""
    global current_pin
    name = accounts[current_pin]["name"]
    current_pin = None
    clear_screen()
    print_header()
    print(f"  👋  Goodbye, {name}!")
    print("      Thank you for using SecureBank ATM.")
    print_footer()
    press_enter()


# ── Menu ──────────────────────────────────────────────────────
def show_menu():
    """Display the main menu and route user selection."""
    while True:
        clear_screen()
        print_header()
        print(f"  👤  {accounts[current_pin]['name']}")
        print_footer()
        print("  1.  💰  Check Balance")
        print("  2.  ⬆️   Deposit")
        print("  3.  ⬇️   Withdraw")
        print("  4.  📋  Transaction History")
        print("  5.  ⏏️   Logout")
        print_footer()

        choice = input("\n  Select option (1-5): ").strip()

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            transaction_history()
        elif choice == "5":
            logout()
            break
        else:
            print("  ⚠️  Invalid option. Please enter 1-5.")
            press_enter()


# ── Entry Point ───────────────────────────────────────────────
def main():
    """Main program loop — keeps ATM running until user exits."""
    while True:
        if login():
            show_menu()

        clear_screen()
        print_header()
        again = input("  Use ATM again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thank you for using SecureBank ATM. Goodbye! 👋")
            print_footer()
            break


if __name__ == "__main__":
    main()
