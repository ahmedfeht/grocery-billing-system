from billing import (
    calculate_subtotal,
    calculate_discount,
    calculate_tax,
    calculate_final_total
)

products = {
    1: ["Rice", 10.00],
    2: ["Milk", 5.00],
    3: ["Bread", 3.00],
    4: ["Eggs", 8.00],
    5: ["Chicken", 15.00]
}

print("================================")
print("      GROCERY BILLING SYSTEM")
print("================================")

customer_name = input("Enter customer name: ")

cart = []
subtotal = 0

while True:
    print("\nAvailable Products:")

    for number, details in products.items():
        print(number, "-", details[0], "- RM", format(details[1], ".2f"))

    try:
        choice = int(input("\nChoose product (1-5): "))
    except ValueError:
        print("Please enter a number.")
        continue

    if choice not in products:
        print("Invalid product!")
        continue

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Please enter a valid quantity.")
        continue

    if quantity <= 0:
        print("Quantity must be more than 0.")
        continue

    product_name = products[choice][0]
    price = products[choice][1]

    item_total = calculate_subtotal(price, quantity)

    cart.append([product_name, price, quantity, item_total])
    subtotal += item_total

    more = input("Add another product? (y/n): ").lower()

    if more != "y":
        break

discount = calculate_discount(subtotal)
after_discount = subtotal - discount

tax = calculate_tax(after_discount)

final_total = calculate_final_total(
    subtotal,
    discount,
    tax
)

print("\n================================")
print("             RECEIPT")
print("================================")
print("Customer:", customer_name)

for item in cart:
    print(
        item[0],
        "x", item[2],
        "= RM", format(item[3], ".2f")
    )

print("--------------------------------")
print("Subtotal: RM", format(subtotal, ".2f"))
print("Discount: RM", format(discount, ".2f"))
print("Tax (6%): RM", format(tax, ".2f"))
print("Final Total: RM", format(final_total, ".2f"))
print("================================")
print("Thank you for shopping!")