#basis of the program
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

