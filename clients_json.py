clients = [
    {"company": "LJs Automation", "hours_saved": 5, "hourly_wage": 40},
    {"company": "CBRE", "hours_saved": 10, "hourly_wage": 50},
    {"company": "JLL", "hours_saved": 20, "hourly_wage": 60}
]
for lead in clients:
    yearly_savings = lead["hours_saved"] * lead["hourly_wage"] * 52
    if yearly_savings >= 50000:
        print(f"{lead["company"]}, ${yearly_savings:,.2f} - Priority Deal")
    else:
        print(f"{lead["company"]}, ${yearly_savings:,.2f} - Standard Deal")