def main():
    print("This is a amonthly payment loan calculater")
    print("")


    principal = float(input("Lnput the loan amount: "))
    apr = float(input("Input the annual intrest rate:"))
    years = int(input("Input amount of years: "))


    monthly_interest_rate = apr / 1200
    amount_of_months = years * 12
    monthly_payment = principal * monthly_interest_rate / (1 - (1 + monthly_interest_rate) ** (-amount_of_months))


    print("the monthly payment for this loan is :$%.2f" % monthly_payment)

main()