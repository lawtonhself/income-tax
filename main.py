# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 12: Calculate income tax
# Calculate income tax for the given income by adhering to the rules below
"""
Taxable Income	Rate (in %)
First $10,000	0
Next $10,000	10
The remaining	20
"""


# Takes in user input and casts it as an int
USER_INPUT = int(input("What is your income? "))
INCOME_TAX = 0


def calculate_income_tax(i):
    """
    goes through if statements and calculates the income tax. 
    """
    if i <= 10000:
        j = 0
        return j
    elif 10000 > i <= 20000:
        j = (i - 10000) * .1
        return j
    elif i > 20000:
        j = (i - 20000) * .2 + 1000
        return j


INCOME_TAX = calculate_income_tax(USER_INPUT)
print(INCOME_TAX)
