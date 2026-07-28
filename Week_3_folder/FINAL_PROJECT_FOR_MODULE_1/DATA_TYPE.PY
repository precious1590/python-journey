#Supermarket Checkout


item_name = input("What Item did you select:")
quantity = int(input("Quantity:"))
price = int(input("Price per unit:"))
total = quantity * price

print(item_name, "is", total, "Naira proceed to payment")
