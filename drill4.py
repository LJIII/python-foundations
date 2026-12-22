daily_sales_totals = [1,152,234]
print(daily_sales_totals[0])
new_sale_question = input("Enter one new daily sale:")
new_sale = int(new_sale_question)
daily_sales_totals.append(new_sale)
print(len(daily_sales_totals))
for sale in daily_sales_totals:
    if sale >= 200:
        print(f"{sale} Gold Day!")
    elif sale >= 100:
        print(f"{sale} Silver Day!")
    else:
        print(f"{sale} Bronze Day")
        