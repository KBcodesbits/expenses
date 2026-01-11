import json
import time

def load_data():
    try:
        with open('expenses_save.json', 'r') as file:    
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = {}
    return expenses

def save_data(expenses):
    with open("expenses_save.json", "w") as file:
        json.dump(expenses, file)
    
#expense tracker format
#{date: {expense: , expense_type: , expense_amount: }}


def add_expense(expenses):
    date = input("What is the date of the expense? ")
    expense = input("What is the name of the expense? ")
    e_type = input("What type of expense? ie fuel, house, car, fun ")
    amount = int(input("How much was the expense? "))
    expenses[date] = {"expense": expense, "expense type": e_type,"amount": amount}
    print(expenses)








def main():
    expenses = load_data()
    print(expenses)
    print("Expense tracker initialized. What would you like to do?")
    selection = input("[a] for add expense, [f] for find expense, [e] for edit expense: ")
    if selection == 'a':
        add_expense(expenses)
        save_data(expenses)
if __name__ == "__main__":
    main()