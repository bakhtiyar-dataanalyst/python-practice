# Personal Monthly Budget Calculator

salary = float(input("Enter your monthly salary: "))
rent = float(input("Enter your monthly rent: "))
food = float(input("Enter your monthly food expense: "))
travel = float(input("Enter your monthly travel expense: "))
misc = float(input("Enter your monthly miscellaneous expense: "))

total_expense = rent + food + travel + misc
remaining_money = salary - total_expense
savings_percent = (remaining_money / salary) * 100

print("\n==== MONTHLY BUDGET SUMMARY ====")
print(f"Total Expense: {round(total_expense, 2)}")
print(f"Remaining Money: {round(remaining_money, 2)}")
print(f"Savings: {round(savings_percent, 2)}%")