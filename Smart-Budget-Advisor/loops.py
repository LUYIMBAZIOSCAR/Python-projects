# A loop runs a block of code repeatedly without rewriting multiple times
  
# For loop
# This is used to iterate (go through) a sequence like a list,tuple or dictionary. 
# They are typically used when you know the number of times you want the loop to run
fruits=['apple','banana','cherry']

for fruit in fruits:
    print(fruit)
students=['Oscar','Mayer','Johnson']  
for student in students:
    print(f'This is a {student}')  

 # example using range()
for a in range(7):
    print(a,"Hello")


# 2. While loops
# This is used to execute a set of statements as long as a condition is true  
# This is used when you don't know how many times to run the loop but you know the condition that must be met

# Example : If we want to count from one up to until 5
count=1
while count<5:
    print(f'The count is ')
    count=count + 1

# Controlling Loop flow using break and continue
numbers=[1,2,3,4,5]  
for num in numbers:
    if num == 4: # Stop the loop when four is reached
        break
    print(num)  

# Example using continue
for x in range(5):
    if x% 2==0:
        continue #Skip the print statement for this number
    print(f'{x} is odd')   

# A loop that prints even numbers from 2 to 10

for a in range(11) :
    if a%2!= 0 or a==0:
        continue # This skips all odd numbers
    
    print(f'{a} is even')

# Tracking expenses for days using a loop 
days=int(input('How many days do you want to record: '))  
total=0

for i in range(days):
    expense=float(input(f'Enter your expense for Day {i+1}: '))
    total += expense
    average=total/days
    print(f'Total spent:{total},Average per day:{average}')




     


