"""Meal Cost Calculator supporting tax, tip, payment, and change calculation."""


def read_non_negative_float(prompt: str) -> float:
    """Prompt until the user enters a non-negative number."""
    while True:
        try:
            value = float(input(prompt).strip())
            if value >= 0:
                return value
            print("Value cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def read_non_negative_int(prompt: str) -> int:
    """Prompt until the user enters a non-negative whole number."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value >= 0:
                return value
            print("Quantity cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main() -> None:
    child_meal_price = read_non_negative_float("Enter the price of a child's meal: ₦")
    adult_meal_price = read_non_negative_float("Enter the price of an adult's meal: ₦")
    num_children = read_non_negative_int("Enter the number of children: ")
    num_adults = read_non_negative_int("Enter the number of adults: ")

    drink_price = read_non_negative_float("Enter the price of a drink (0 if none): ₦")
    num_drinks = read_non_negative_int("Enter the number of drinks: ")

    appetizer_price = read_non_negative_float("Enter the price of an appetizer (0 if none): ₦")
    num_appetizers = read_non_negative_int("Enter the number of appetizers: ")

    subtotal = (
        (child_meal_price * num_children)
        + (adult_meal_price * num_adults)
        + (drink_price * num_drinks)
        + (appetizer_price * num_appetizers)
    )
    print(f"\nMeal subtotal: ₦{subtotal:,.2f}")

    tax_rate = read_non_negative_float("Enter the sales tax rate (e.g., 7.5 for 7.5%): ")
    sales_tax = subtotal * (tax_rate / 100)
    print(f"Sales tax: ₦{sales_tax:,.2f}")

    tip_rate = read_non_negative_float("Enter the tip percentage (e.g., 10 for 10%, 0 if none): ")
    tip_amount = subtotal * (tip_rate / 100)
    print(f"Tip amount: ₦{tip_amount:,.2f}")

    total_price = subtotal + sales_tax + tip_amount
    print(f"Total price: ₦{total_price:,.2f}")

    payment_amount = read_non_negative_float("Enter the payment amount: ₦")
    difference = payment_amount - total_price
    if difference < 0:
        print(f"Insufficient payment. Balance remaining: ₦{abs(difference):,.2f}")
    else:
        print(f"Change: ₦{difference:,.2f}")

    print("\nThank you for your purchase! Enjoy your meal!")


if __name__ == "__main__":
    main()
