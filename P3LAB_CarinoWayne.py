# Name: Wayne Carino
# Date: 3/22/2026
# Assignment: P3LAB
# Description: Create a program that asks the user to enter an amount of money as a float and then calculates the most efficient combination of dollars and coins needed to make that amount.

# Prompt the user to enter an amount of money as a float
amount = float(input("Enter an amount of money: $"))
print(f"Change Amount: ${amount:.2f}")

# Converting the value to an integer 
# Using round instead of int to ensure that the value is rounded correctly to the nearest penny
amount = round(amount * 100)
print(f"Change Amount: {amount}")

# Determine how many dollars are needed
dollars = amount // 100
amount = amount - (dollars * 100) 

# Determine how many quarters are needed
quarters = amount // 25
amount = amount - (quarters * 25)

# Determine how many dimes are needed
dimes = amount // 10
amount = amount - (dimes * 10)

# Determine how many nickels are needed
nickels = amount // 5
amount = amount - (nickels * 5)

# Determine how many pennies are needed
pennies = amount

# Write if statements to display the number of dollars and coins needed, ensuring that the correct singular or plural form is used based on the quantity.
# Only display denominations that are needed (i.e., those with a quantity greater than zero).
if dollars > 0:
    if dollars == 1: print(f"{dollars} Dollar")
    else: print(f"{dollars} Dollars")

if quarters > 0:
    if quarters == 1: print(f"{quarters} Quarter")
    else: print(f"{quarters} Quarters")

if dimes > 0:
    if dimes == 1: print(f"{dimes} Dime")
    else: print(f"{dimes} Dimes")

if nickels > 0:
    if nickels == 1: print(f"{nickels} Nickel")
    else: print(f"{nickels} Nickels")

if pennies > 0:
    if pennies == 1: print(f"{pennies} Penny")
    else: print(f"{pennies} Pennies")
    
if dollars == 0 and quarters == 0 and dimes == 0 and nickels == 0 and pennies == 0: print("No Change Needed.")