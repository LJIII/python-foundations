def calculate_yearly_roi(hours, wage):
    yearly = hours * wage * 52
    return yearly
    
try:
    company_name = input("What is the company name?: ")
    weekly_hours_saved_prompt = input("How many hours a week do you save?: ")
    weekly_hours_saved = float(weekly_hours_saved_prompt)
    hourly_wage_prompt = input("Whats the hourly wage?: ")
    hourly_wage = float(hourly_wage_prompt)
    yearly_savings = calculate_yearly_roi(weekly_hours_saved, hourly_wage)
    if yearly_savings >= 50000:
        print(f"{company_name}, ${yearly_savings:,.2f} - Priority Deal!")
    else:
        print(f"{company_name}, ${yearly_savings:,.2f} - Standard Deal")
except ValueError:
    print("Please enter a valid number, like 1, 2, 3.")