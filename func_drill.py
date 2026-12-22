def calculate_payout(tickets, rates):
    payout = tickets * rates
    return payout

client_a = calculate_payout(14, 10)
client_b = calculate_payout(20, 15)

print(f"client_a's total payout: ${client_a:,.2f}")
print(f"client_b's total payout: ${client_b:,.2f}")