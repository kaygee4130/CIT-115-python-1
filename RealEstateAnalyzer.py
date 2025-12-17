# ------------------------------------------------------------
# getFloatInput
# ------------------------------------------------------------
def getFloatInput(sPrompt):
    while True:
        try:
            fValue = float(input(sPrompt))
            if fValue <= 0:
                print("Input a number that is greater than 0.")
            else:
                return fValue
        except ValueError:
            print("Input a valid numeric value.")

# ------------------------------------------------------------
# getMedian
# ------------------------------------------------------------
def getMedian(lstValues):
    iCount = len(lstValues)
    iMid = iCount // 2

    if iCount % 2 == 1:
        return lstValues[iMid]
    else:
        return (lstValues[iMid - 1] + lstValues[iMid]) / 2
# ------------------------------------------------------------
# main
# ------------------------------------------------------------
def main():
    lstSales = []

    while True:
        fSale = getFloatInput("Enter property sales value: ")
        lstSales.append(fSale)

        sAgain = input("Enter another value Y or N: ").upper()
        while sAgain not in ("Y", "N"):
            sAgain = input("Enter another value Y or N: ").upper()

        if sAgain == "N":
            break

    lstSales.sort()

    for i, fValue in enumerate(lstSales, start=1):
        print(f"Property {i} = ${fValue:,.2f}")

    fMin = min(lstSales)
    fMax = max(lstSales)
    fTotal = sum(lstSales)
    fAverage = fTotal / len(lstSales)
    fMedian = getMedian(lstSales)
    fCommission = fTotal * 0.03

    print(f"Minimum:   ${fMin:,.2f}")
    print(f"Maximum:   ${fMax:,.2f}")
    print(f"Total:     ${fTotal:,.2f}")
    print(f"Average:   ${fAverage:,.2f}")
    print(f"Median:    ${fMedian:,.2f}")
    print(f"Commission:${fCommission:,.2f}")

main()

