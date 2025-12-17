# 1) Ask for name
sName = input("Name of person that we are calculating the grades for: ")

# 2) Ask for four whole-number test scores
iTest1 = int(input("Test 1: "))
iTest2 = int(input("Test 2: "))
iTest3 = int(input("Test 3: "))
iTest4 = int(input("Test 4: "))

# 3) Ask if the lowest grade should be dropped
sDropLowest = input("Do you wish to Drop the Lowest Grade Y or N? ")

# 4) Validate test scores
if iTest1 <= 0 or iTest2 <= 0 or iTest3 <= 0 or iTest4 <= 0:
    print("Test scores must be greater than 0")
else:
    # 5) Validate Y/N (no strip, no lower)
    if sDropLowest != "Y" and sDropLowest != "y" and sDropLowest != "N" and sDropLowest != "n":
        print("Enter Y or N to Drop the Lowest Grade.")
    else:
        # 6) Calculate average
        if sDropLowest == "Y" or sDropLowest == "y":
            # Find the lowest manually
            lowest = iTest1
            if iTest2 < lowest:
                lowest = iTest2
            if iTest3 < lowest:
                lowest = iTest3
            if iTest4 < lowest:
                lowest = iTest4

            total = iTest1 + iTest2 + iTest3 + iTest4 - lowest
            fAverage = total / 3.0
        else:
            fAverage = (iTest1 + iTest2 + iTest3 + iTest4) / 4.0

        # 7) Determine letter grade
        if fAverage >= 97.0:
            sLetter = "A+"
        elif fAverage >= 94.0:
            sLetter = "A"
        elif fAverage >= 90.0:
            sLetter = "A-"
        elif fAverage >= 87.0:
            sLetter = "B+"
        elif fAverage >= 84.0:
            sLetter = "B"
        elif fAverage >= 80.0:
            sLetter = "B-"
        elif fAverage >= 77.0:
            sLetter = "C+"
        elif fAverage >= 74.0:
            sLetter = "C"
        elif fAverage >= 70.0:
            sLetter = "C-"
        elif fAverage >= 67.0:
            sLetter = "D+"
        elif fAverage >= 64.0:
            sLetter = "D"
        elif fAverage >= 60.0:
            sLetter = "D-"
        else:
            sLetter = "F"

        # 8) Display results
        print(sName, "test average is:", format(fAverage, ".1f"))
        print("Letter Grade for the test is:", sLetter)
