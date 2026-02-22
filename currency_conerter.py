def main():
    print("This program converts us to pounds sterling ")
    print()

    dollars = eval(input("Enter amount in dollsrs : "))
    pounds = convert_to_pounds(dollars)

    print("Thaat is ", pounds ,"pounds.")

convert_to_pounds = lambda dollars : dollars * 0.82

main()