#Input Values
name = str(input("Please enter your name: "))
principal = int(input("Please enter the principal amount in KSH: "))
rate = float(input("Enter the interest rate per annum in percentage: "))
time = float(input("Please enter the time in years: "))
#Do calculations
interest = principal*(rate)/100*time
total = principal + interest
percentage = (interest * 100) / principal
#Print out the results
print(f"Hello, {name}. The total amount after {time} years is KSH {total:.2f}.")
print(f"Your interest in {time} years is KSH {interest:.2f}.")
print(f"Your principal amount of KSH {principal} has given a return of {percentage:.2f}%") 