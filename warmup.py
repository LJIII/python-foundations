prices = [15,60,25]
price_question = input("Whats the new price?:")
new_price = int(price_question)
prices.append(new_price)
print(len(prices))
for price in prices:
    if price >= 50:
            print(f"{price} is a big purchase!")
    else:
        print(f"{price} is a small purchase")
