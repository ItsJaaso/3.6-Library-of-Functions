def functionOne():
    print("My Student ID is joeeli7267")


def functionTwo():
    # Ask for first number
    num1 = float(input("Please enter a number: "))
    # Ask for second number
    num2 = float(input("Please enter a number: "))

    sumNumbers = num1 + num2

    print(f"The sum of {int(num1)} and {int(num2)} is {int(sumNumbers)}.")

    return sumNumbers


def functionThree(sumValue):
    if sumValue > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")

    return 7267


def main():
    functionOne()   # Prints student ID

    totalSum = functionTwo()   # Gets the sum returned

    returnedId = functionThree(totalSum)   # Passes sum to functionThree

    print(f"functionThree returned the value of {returnedId}.")  


main()
