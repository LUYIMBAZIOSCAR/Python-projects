# A list stores multiple items in one variable-just like shopping list, or a list of expenses
expenses=[2000,1500,800,500]
print(expenses)
print(f'First Expense:{expenses[0]}') # Getting the first item of the list
print(f'Total items:{len(expenses)}') # Getting the number of items in the list using the len() function

# Manipulating the list
# Adding an item to the list
expenses.append(1000)
print(expenses)

# Removing an item from the list
expenses.remove(500)
print(expenses)

# Updating the list
expenses[1]=1300
print(expenses)
