try:
    hourly_wage_question = input("what is the hourly wage?: ")
    hourly_wage = float(hourly_wage_question)
    yearly_pay = hourly_wage * 40 * 52
    print(f"yearly pay is ${yearly_pay:,.2f}")

except ValueError:
    print("Please enter a valid number!")