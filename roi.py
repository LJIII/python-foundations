client = input("what is the client's company name? ")
hours_text = input("How many hours do they waste per week? ")
hours_saved = float(hours_text)
wage_text = input("What is the hourly wage? ")
hourly_wage = float(wage_text)

weekly_savings = hours_saved * hourly_wage
yearly_savings = weekly_savings * 52

print(f"Weekly Savings for {client}: ${weekly_savings:,.2f}")
print(f"Yearly Savings for {client}: ${yearly_savings:,.2f}")

if yearly_savings >= 100000:
    print("TIER 1 ENTERPRISE: Book executive AI workshop immediately!")
elif yearly_savings >= 25000:
    print("TIER 2 MID-MARKET: Pitch custom AI automation retainer!")  
else:
    print("TIER 3 Starter: Send Self-serve template.")

