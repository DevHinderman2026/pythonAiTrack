# Name: Russell Hinderman
# Date: December 1, 2026
# Program: snack2.py
# Description: Takes a snack bar order and prints the subtotal, tax, and total, using functions.

TAX_RATE = 0.07


def calculate_subtotal(price, quantity):
    """Purpose: works out the cost before tax.
    Parameters: price, the price of one item; quantity, how many were ordered.
    Returns: the price times the quantity."""
    return price * quantity


def calculate_tax(subtotal):
    """Purpose: works out the tax on a subtotal.
    Parameter: subtotal, the cost before tax.
    Returns: the subtotal times TAX_RATE."""
    return subtotal * TAX_RATE


def format_money(amount):
    """Purpose: turns an amount into money text.
    Parameter: amount, a number of dollars.
    Returns: text with a dollar sign and 2 decimal places, like $10.70."""
    return f"${amount:.2f}"


def main():
    """Purpose: runs the snack bar order from start to finish.
    Parameters: none. Returns: nothing."""
    # Input
    customer = input("Customer name: ")
    item = input("Item: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    # Processing
    subtotal = calculate_subtotal(price, quantity)
    tax = calculate_tax(subtotal)
    total = subtotal + tax

    # Output
    print()
    print(f"Receipt for {customer}")
    print(f"{quantity} {item}")
    print(f"Subtotal: {format_money(subtotal)}")
    print(f"Tax: {format_money(tax)}")
    print(f"Total: {format_money(total)}")


if __name__ == "__main__":
    main()
