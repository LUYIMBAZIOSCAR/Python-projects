# Combining lists and variables to print student balances
Balances=[{'name':'Oscar','balance':5000},{'name':'John','balance':3000},
          {'name':'Monica','balance':4000}]

# Looping through the list to print
for balance in Balances:
    print(f'{balance['name']} has a balance of {balance['balance']}')

