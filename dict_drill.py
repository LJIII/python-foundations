client = {
    "name":"LJs atuomation",
    "tickets":34,
    "status":"new"
}

print(f"{client["name"]} current ticket count is: {client["tickets"]}")
client["status"] = "Active"
client["rate_per_ticket"] = 50
total_vaule = client["tickets"] * client["rate_per_ticket"]
print(client)
print(f"{client["name"]} current status is {client["status"]} and the total vaule is ${total_vaule:,.2f}")