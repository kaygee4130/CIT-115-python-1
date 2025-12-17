import math

# ------------------------------------------------------------
# Validates user float input
# ------------------------------------------------------------
def getFloatInput(sPrompt):
    while True:
        try:
            fValue = float(input(sPrompt))
            if fValue <= 0:
                print("Error: Value must be a positive, non-zero number.")
            else:
                return fValue
        except ValueError:
            print("Error: Please enter a valid number.")

# ------------------------------------------------------------
# Returns total gallons needed (rounded up)
# ------------------------------------------------------------
def getGallonsOfPaint(fSquareFeet, fFeetPerGallon):
    fGallons = fSquareFeet / fFeetPerGallon
    return math.ceil(fGallons)

# ------------------------------------------------------------
# Returns total labor hours needed
# ------------------------------------------------------------
def getLaborHours(fLaborHoursPerGallon, iTotalGallons):
    return fLaborHoursPerGallon * iTotalGallons

# ------------------------------------------------------------
# Returns labor cost
# ------------------------------------------------------------
def getLaborCost(fLaborHours, fLaborCostPerHour):
    return fLaborHours * fLaborCostPerHour

# ------------------------------------------------------------
# Returns paint cost
# ------------------------------------------------------------
def getPaintCost(iTotalGallons, fPaintPrice):
    return iTotalGallons * fPaintPrice

# ------------------------------------------------------------
# Returns tax rate based on state
# ------------------------------------------------------------
def getSalesTax(sState):
    sState = sState.upper()

    if sState == "CT":
        return 0.06
    elif sState == "MA":
        return 0.0625
    elif sState == "ME":
        return 0.085
    elif sState == "NH":
        return 0.0
    elif sState == "RI":
        return 0.07
    elif sState == "VT":
        return 0.06
    else:
        return 0.0

# ------------------------------------------------------------
# Prints full estimate and writes to output file
# ------------------------------------------------------------
def showCostEstimate(
    fSquareFeet, fPaintPrice, fFeetPerGallon, fLaborHoursPerGallon,
    fLaborCostPerHour, sState, sCustomerLastName
):
    iGallons = getGallonsOfPaint(fSquareFeet, fFeetPerGallon)
    fLaborHours = getLaborHours(fLaborHoursPerGallon, iGallons)
    fLaborCost = getLaborCost(fLaborHours, fLaborCostPerHour)
    fPaintCost = getPaintCost(iGallons, fPaintPrice)
    fTaxRate = getSalesTax(sState)
    fTax = (fLaborCost + fPaintCost) * fTaxRate
    fTotalCost = fLaborCost + fPaintCost + fTax

    print()
    print(f"Gallons of paint: {iGallons}")
    print(f"Hours of labor: {fLaborHours:.1f}")
    print(f"Paint charges: ${fPaintCost:,.2f}")
    print(f"Labor charges: ${fLaborCost:,.2f}")
    print(f"Tax: ${fTax:,.2f}")
    print(f"Total cost: ${fTotalCost:,.2f}")

    sFileName = f"{sCustomerLastName}_PaintJobOutput.txt"

    with open(sFileName, "w") as file:
        file.write(f"Gallons of paint: {iGallons}\n")
        file.write(f"Hours of labor: {fLaborHours:.1f}\n")
        file.write(f"Paint charges: ${fPaintCost:,.2f}\n")
        file.write(f"Labor charges: ${fLaborCost:,.2f}\n")
        file.write(f"Tax: ${fTax:,.2f}\n")
        file.write(f"Total cost: ${fTotalCost:,.2f}\n")

    print(f"\nFile: {sFileName} was created.")

# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------
def main():
    print("Paint Job Estimator")
    print("--------------------")

    fSquareFeet = getFloatInput("Enter wall space in square feet: ")
    fPaintPrice = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallon = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallon = getFloatInput("How many labor hours per gallon: ")
    fLaborCostPerHour = getFloatInput("Labor charge per hour: ")

    sState = input("State job is in (2-letter code): ")
    sCustomerLastName = input("Customer Last Name: ")

    showCostEstimate(
        fSquareFeet, fPaintPrice, fFeetPerGallon,
        fLaborHoursPerGallon, fLaborCostPerHour,
        sState, sCustomerLastName
    )

main()
