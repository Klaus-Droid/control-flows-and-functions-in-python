def calculate_discount(price, discount_percent):
    """
    Returns the final price after applying the discount if discount_percent >= 20.
    Otherwise, returns the original price unchanged.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100.0)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# ---- Main program ----
try:
    # 1) Prompt user for inputs
    price_input = float(input("Enter the original price: "))
    discount_input = float(input("Enter the discount percentage: "))

    # (Optional basic checks)
    if price_input < 0:
        print("Price cannot be negative.")
    elif discount_input < 0:
        print("Discount percentage cannot be negative.")
    else:
        # 2) Calculate final price using the function
        final_price = calculate_discount(price_input, discount_input)

        # 3) Display result
        if discount_input >= 20:
            print(f"Discount applied: {discount_input:.2f}%")
            print(f"Final price: {final_price:.2f}")
        else:
            print("Discount less than 20% — no discount applied.")
            print(f"Price to pay: {final_price:.2f}")

except ValueError:
    print("Please enter numeric values for price and discount percentage.")
