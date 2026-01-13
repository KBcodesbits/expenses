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
    if len(expenses[date]) > 0:
        expenses[date].append({"expense": expense, "expense type": e_type,"amount": amount})
    else:
        expenses[date] = [{"expense": expense, "expense type": e_type,"amount": amount}]
    print((expenses[date]))




def find_expense(expenses):
    expense = input("Which date's expenses would you like to see? ")
    #find most expensive transaction of the day
    #tell total spent for the day
    







def main():
    expenses = load_data()
    print(expenses)
    print("Expense tracker initialized. What would you like to do?")
    selection = input("[a] for add expense, [f] for find expense, [e] for edit expense, [q] to quit: ")
    if selection == 'a':
        add_expense(expenses)
        save_data(expenses)
    elif selection == 'q':
        exit()
    elif selection == 'f':
        find_expense(expenses)
if __name__ == "__main__":
    main()