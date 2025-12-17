
# ------------------------------
# 1. GET USER INPUT WITH VALIDATION
# ------------------------------

# Deposit
while True:
    sDeposit = input("What is the Original Deposit (positive value): ")
    try:
        fDeposit = float(sDeposit)
        if fDeposit > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except:
        print("Input must be a positive numeric value")

# Interest Rate Percentage
while True:
    sRate = input("What is the Interest Rate (positive value): ")
    try:
        fRate = float(sRate)
        if fRate > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except:
        print("Input must be a positive numeric value")

# Number of Months
while True:
    sMonths = input("What is the Number of Months (positive value): ")
    try:
        iMonths = int(float(sMonths))
        if iMonths > 0:
            break
        else:
            print("Input must be a positive numeric value")
    except:
        print("Input must be a positive numeric value")

# Goal Amount
while True:
    sGoal = input("What is the Goal Amount (can enter 0 but not negative)): ")
    try:
        fGoal = float(sGoal)
        if fGoal >= 0:
            break
        else:
            print("Input must be 0 or greater")
    except:
        print("Input must be 0 or greater")


# ------------------------------
# 2. INTEREST RATE CONVERSION
# ------------------------------

# Convert percent to decimal, then monthly rate
fRateDecimal = fRate / 100
fMonthlyRate = fRateDecimal / 12


# ------------------------------
# 3. MONTH-BY-MONTH OUTPUT
# ------------------------------

fBalance = fDeposit

for iMonthCounter in range(1, iMonths + 1):

    # Monthly interest
    fInterest = fBalance * fMonthlyRate

    # New balance
    fBalance = fBalance + fInterest

    # Output formatted
    print("Month:", iMonthCounter, " Account Balance is: $", format(fBalance, ",.2f"))


# ------------------------------
# 4. LOOP TO FIND WHEN GOAL IS REACHED
# ------------------------------

if fGoal > 0:

    fGoalBalance = fDeposit
    iGoalMonths = 0

    # Keep looping until balance reaches goal
    while fGoalBalance < fGoal:

        fInterest = fGoalBalance * fMonthlyRate
        fGoalBalance = fGoalBalance + fInterest
        iGoalMonths = iGoalMonths + 1

    print("It will take:", format(iGoalMonths, ",d"),
          "months to reach the goal of $", format(fGoal, ",.2f"), sep="")
