leads = ["Bay Area Plumbing", "Apex HVAC", "Golden Gate Roofing"]

print(f"Total leads in queue: {len(leads)}")
print(f"Frist lead up: {leads[0]}")

new_lead = input("Enter a new lead company name to add: ")
leads.append(new_lead)

print(f"Update total leads: {len(leads)}")
print(f"Full queue: {leads}")

print(f"4th lead up: {leads[3]}")

print("\n--- STARTING AUTOMATED OUTREACH ---")
for lead in leads:
    if lead == "Bay Area Plumbing":
        print(f"VIP PRIORITY: Call {lead} first!")
    else:
        print(f"Sending AI pitch to : {lead}")
