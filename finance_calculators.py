import math
 
# Print message to user on type on calculations a user can perfom
print("Investment - to calculate the amount of interest you'll earn on your investment.")
print("Bond - to calculate the amount you'll have to pay on a home loan.")

# User selects between investment and bond
selection = input("Enter either “investment” or “bond” from the menu above to proceed: ")
selection = selection.lower()

# Checks if user select investment or bond if correct and then accept the following inputs
if selection == "investment":
    deposit = float(input("Enter amount of money to be deposited: "))
    rate = float(input("Please enter intrest rate: "))
    time = int(input("Please enter amount of years you want to invest: "))
    intrest = input("Please choose between simple and compound intrest: ")
    intrest = intrest.lower()

    # User choose between simple intrest and compound intrest
    if intrest == "simple":

        # formula for simple intrest
        simple_intrest = deposit * (1 + rate/100 * time)
        print(simple_intrest)
    elif intrest == "compound":
        # formula for compound intrest
        compound_interest = deposit * math.pow((1 + rate/100), time)
        print(compound_interest)
    else:
        print("provide correct details")

# This will run if user select bond calculation 
elif selection == "bond":
    house_value = float(input("Please enter value of your house: "))
    rate = float(input("Enter the rate: "))
    time = int(input("please enter amount of months to repay: "))

    # formula for bond calculation
    bond_repay = ((rate/100)/12 * house_value)/(1 - (1 + ((rate/100)/12)) ** (-time))
    print(bond_repay)

# else statement if user enter wrond details
else:
    print("Please provide correct details")



