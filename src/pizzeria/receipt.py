"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
Order is a list of (pizza, size, extras)
"""
# Mysterious names, r, t, o, p, e, x, t, d, n, s
# Magic numbers, 25, 10, 28?, 0.1, 300, 49, 36 Most magic numbers are in reciept
# Primitive obsession: o[0], o[1]
# Duplicated code: The formatting for the reciept is written seven times
# Comments: 10% off for students and seniors but it only checks for students
# x*1.25 for the bigger one. Unclear what bigger one means. Family is 2x price
# Repeated coditionals. Price is a menu in disguise.
# Reciept does too much. Should be formatting the reciept but is processing the order

MENU = {"margherita": 85, "vesuvio": 95, "funghi": 95, "capricciosa": 105, "quattro stagioni": 115}
DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300
STUDENT_DISCOUNT_RATE = 0.1


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    total = calculate_pizza_subtotal(order)
    receipt = format_receipt_lines(order)
    receipt.append("-" * 36)
    receipt.append(line("Subtotal", total))
    discount = determine_student_discount(total, student)
    if discount > 0:
        receipt.append(line("Student discount", -discount))
        total = total - discount
    if delivery:
        amount = delivery_cost(total)
        receipt.append(line("Delivery", amount))
        total = total + amount
    receipt.append("=" * 36)
    receipt.append(line("Total", total))
    receipt.append(line("of which VAT", calculate_vat(total)))
    return "\n".join(receipt)


def pizza_price(pizza, size):
    """Return the price of a pizza."""

    if pizza not in MENU:
        raise ValueError("No such pizza: " + pizza)

    price = MENU[pizza]

    if size == "small":
        price *= 0.8
    elif size == "family":
        price *= 2
    return price


def line(text, cost):
    return text.ljust(28) + f"{cost:8.2f}"


def extras_price(size, extras):
    extra_cost = 0
    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            extra_cost += 25
        else:
            extra_cost += 10
    if size == "family":
        extra_cost = extra_cost * 2

    return extra_cost


def delivery_cost(total):
    if total >= FREE_DELIVERY_FROM:
        return 0
    return DELIVERY_FEE


def calculate_pizza_subtotal(order):
    total = 0
    for pizza, size, extras in order:
        total += calculate_pizza_order_price(pizza, size, extras)
    return total


def format_receipt_lines(order):
    receipt = []
    for pizza, size, extras in order:
        cost = calculate_pizza_order_price(pizza, size, extras)

        receipt_line = size.capitalize() + " " + pizza
        receipt.append(line(receipt_line, cost))
        if extras:
            receipt.append("  + " + ", ".join(extras))
    return receipt


def calculate_vat(total):
    return total - total / 1.12


def calculate_pizza_order_price(pizza, size, extras):
    return pizza_price(pizza, size) + extras_price(size, extras)


def determine_student_discount(total, student):
    if student and total > 0:
        return total * STUDENT_DISCOUNT_RATE
    return 0
