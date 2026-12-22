weekly_hours_saved = [2.5,15.0,45.0]
new_hours_saved_question = input("Enter new hours saved: ")
new_hours_saved = float(new_hours_saved_question)
weekly_hours_saved.append(new_hours_saved)
print("Number of Listed Items:",len(weekly_hours_saved))
print("Second Item on the List:",weekly_hours_saved[1])
for hours in weekly_hours_saved:
    yearly_savings = hours * 45 * 52
    if yearly_savings >= 100000:
        print(f"${yearly_savings:,.2f} - Enterprise Deal")
    elif yearly_savings >= 25000:
        print(f"${yearly_savings:,.2f} - Mid-Market Deal")
    else:
        print(f"${yearly_savings:,.2f} - Starter Deal")
        