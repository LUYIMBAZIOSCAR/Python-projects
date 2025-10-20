print("---Expense Tracker---")
print("--Helping track your daily Expenses---")
total_amount=int(input("Enter your total amount of money: "))
print("Your expenses")
food=int(input("Food: "))
transport=int(input("Transport: "))
utilies=int(input("Utilities: "))
total_spent= food+transport+utilies
balance=total_amount-total_spent
print(f'You have spent {total_spent}')
print(f'Your balance is {balance}')