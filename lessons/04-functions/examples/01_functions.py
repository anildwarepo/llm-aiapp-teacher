def tip(bill, percent=15):
    """How much tip to leave."""
    return round(bill * percent / 100, 2)


def describe(bill, percent=15):
    """A sentence about the bill. It uses the function above."""
    extra = tip(bill, percent)
    return f"Bill {bill}, tip {extra}, total {bill + extra}"


print(describe(40))
print(describe(40, percent=20))

# TRY IT: remove the word return from tip. What does Python say, and where?
