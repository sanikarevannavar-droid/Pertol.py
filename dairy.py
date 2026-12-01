fuel = input("Enter fuel type:")
quantity = float(input("Enter quantity:"))
price = float(input("Enter Price per litre:"))
customer_no = float(input("Enter customer number:"))

total = customer_no * price * quantity

print("Total:",total)
print("Fuel type:",fuel)
print("Quantity:",quantity)
print("Price per litre:",price)
print("Customer number:",customer_no)
print("Thank you for your purchase!")
