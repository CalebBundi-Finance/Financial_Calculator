#Input values
Name = str(input("Please enter your name: "))
Total_Income = float(input("Please enter the total revenue of your business in KSH: "))
Total_Expenses = float(input("Please enter the total expenses incurred by your business in KSH:"))
profit_loss = Total_Income - Total_Expenses
#Insert conditionals
if profit_loss < 0:
    Percentage = ((profit_loss*-1) * 100)/Total_Income
    print(f"Hello, {Name}. Your busiiness is running at a loss of KSH {(profit_loss*-1):.2f} which is a {Percentage:.2f}% loss.")
else:
    Percentage = (profit_loss * 100)/Total_Income
    print(f"Hello, {Name}. Your business is running at a profit of KSH {profit_loss:.2f} which is a {Percentage:.2f}% profit.")