price = "1250.50"
qty = "3"

price = float(price)
qty = int(qty)

subtotal = price * qty

service_charge = subtotal * 0.10
total = subtotal + service_charge

print("Subtotal", subtotal)
print("Total", round(total, 2))
print("Rounded", round(total))