balance = 0
transactions = []

def show_balance():
    print(f"Current Balance: ₹{balance}")

def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    transactions.append(f"Deposited ₹{amount}")
    print("Amount deposited successfully.")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
        transactions.append(f"Withdrew ₹{amount}")
        print("Please collect your cash.")

def show_statement():
    print("\nTransaction History:")
    for t in transactions:
        print(t)