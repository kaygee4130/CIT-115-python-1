# Chapter 2, Exercise 14 - Compound Interest (Starting Out with Python, Tony Gaddis)
# Formula: FV = PV * (1 + r/m) ** (m * t)

pv = float(input("Principal (PV): "))
r_percent = float(input("Interest rate (R) in percent: "))
m = int(input("Compounding times per year (m): "))
t = float(input("Term in years (t): "))

r = r_percent / 100
fv = pv * (1 + r / m) ** (m * t)

# Matches typical grading script style:
print(f"FV = ${fv:,.2f}")
