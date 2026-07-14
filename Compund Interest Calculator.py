#Input Values
name = str(input("Please enter your name: "))
p = int(input("Please enter the principal amount in KSH: "))
r = float(input("Enter the interest rate per annum in percentage: "))
t = float(input("Please enter the time in years: "))
n = float(input("Please enter the compounding frequency per year: "))
#Do calculations
a = p*(1 + ((r/100)/n))**(n*t)
interest = a - p
percentage = (interest *100)/p
#Print out the results
print(f"Hello, {name}. The total amount after {t} years is KSH {a:.2f}")
print(f"Your earned interest in {t} years is KSH {interest:.2f}")
print(f"Your principal amount of KSH {p} has given a return of {percentage:.2f}%")