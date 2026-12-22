hours_billed = [12.5,25.0,8.75]
hours_question = input("Enter 1 new hour:")
new_hours = float(hours_question)
hours_billed.append(new_hours)
print(hours_billed[3])
for hours in hours_billed:
    payout = hours * 50
    if payout >= 1000:
        print(f"${payout:,.2f} - Big Invoice")
    else:
        print(f"${payout:,.2f} - Standard Invoice")
