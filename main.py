def calculate_total(price, discount):
    try:
        price = float(price)
        discount = float(discount)

        if price < 0 or not (0 <= discount <= 100):
            return "Error: Invalid numerical data"

        discount_amount = (price / 100) * discount
        final_price = price - discount_amount
        return final_price

    except ValueError:
        return "Error: non-numbers entered"

print("To stop the program, type '/stop' at any time.")

while True:
    user_price = input("\nEnter the cost of the product: ")
    if user_price == "/stop":
        break

    user_discount = input("Enter the discount as a percentage: ")
    if user_discount == "/stop":
        break

    result = calculate_total(user_price, user_discount)

    print(f"Result: {result}")