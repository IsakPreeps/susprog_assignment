"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""
# Mysterious names, r, t, o, p, e, x, t, d, n, s
# Magic numbers, 25, 10, 28?, 0.1, 300, 49, 36 Most magic numbers are in reciept
# Primitive obsession: o[0], o[1]
# Duplicated code: The formatting for the reciept is written seven times
# Comments: 10% off for students and seniors but it only checks for students
# x*1.25 for the bigger one. Unclear what bigger one means. Family is 2x price
# Repeated coditionals. Price is a menu in disguise.
# Reciept does too much. Should be formatting the reciept but is processing the order


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    reciept = []
    total = 0
    # order is a list of (pizza, size, extras)
    for pizza_order in order:
        pizza = pizza_order[0]
        size = pizza_order[1]
        extras = pizza_order[2]

        cost = pizza_price(pizza, size)
        extra_cost = 0
        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extra_cost += 25
            else:
                extra_cost += 10
        if size == "family":
            extra_cost = extra_cost * 2
        reciept_line = size.capitalize() + " " + pizza
        reciept.append(reciept_formatter(reciept_line, cost + extra_cost))
        if len(extras) > 0:
            reciept.append("  + " + ", ".join(extras))
        total = total + cost + extra_cost
    reciept.append("-" * 36)
    reciept.append(reciept_formatter("Subtotal", total))
    # 10 % off for students and seniors
    if student and total > 0:
        discount = total * 0.1
        reciept.append(reciept_formatter("Student discount", -discount))
        total = total - discount
    if delivery:
        if total >= 300:
            reciept.append(reciept_formatter("Delivery", 0))
        else:
            reciept.append(reciept_formatter("Delivery", 49))
            total = total + 49
    reciept.append("=" * 36)
    reciept.append(reciept_formatter("Total", total))
    reciept.append(reciept_formatter("of which VAT", total - total / 1.12))
    return "\n".join(reciept)


def pizza_price(pizza, size):
    """Return the price of a pizza."""
    if pizza == "margherita":
        price = 85
    elif pizza == "vesuvio" or pizza == "funghi":
        price = 95
    elif pizza == "capricciosa":
        price = 105
    elif pizza == "quattro stagioni":
        price = 115
    else:
        raise ValueError("No such pizza: " + pizza)
    if size == "small":
        price = price * 0.8
    elif size == "family":
        price = price * 2
    # x = x * 1.25 for the big one, if we get bigger boxes
    return price


def reciept_formatter(text, cost):
    return text.ljust(28) + f"{cost:8.2f}"
