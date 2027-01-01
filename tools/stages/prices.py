"""What the things in the shop cost.

Every price follows from what the nights bring, so that the money of a player is spent about
as fast as it comes, and there is always something to save for.
"""

# Part of the money that the shop should take.
SHOP_SHARE = 1.0
# Nights before and after an arrival that decide what it costs.
AROUND = 7
# The next level always costs more than the one before, by at least this much.
DEARER = 1.25
# The first things must be within reach after the first night.
FIRST_PRICES = {("slip", 0): 60, ("tray", 0): 90}


def nice(amount):
    """A price somebody would write on a card."""
    step = 5 if amount < 200 else 10 if amount < 500 else 50 if amount < 3000 else 100 if amount < 10000 else 500
    return max(5, round(amount / step) * step)


def find(arrivals, incomes, weights):
    """arrivals: (nights won, id, level), incomes: what each night brings. Returns id: prices."""
    arrivals = sorted(arrivals)
    total = {}
    for after, key, level in arrivals:
        start, end = max(0, after - AROUND), min(len(incomes), after + AROUND + 1)
        near = [weights[other] for night, other, _ in arrivals if start <= night < end]
        share = weights[key] / sum(near)
        price = sum(incomes[start:end]) * SHOP_SHARE * share
        before = total.setdefault(key, [])
        if before:
            price = max(price, before[-1] * DEARER)
        before.append(FIRST_PRICES.get((key, level), nice(price)))
    return total


def waiting(arrivals, incomes, prices):
    """Plays the money alone: buys the cheapest thing as soon as it can be paid.

    Returns the money after each night, and how many things wait to be bought then."""
    money, left, log = 0, [(after, prices[key][level], key) for after, key, level in arrivals], []
    for night, income in enumerate(incomes):
        money += income
        ready = sorted((price, key, after) for after, price, key in left if after <= night + 1)
        for price, key, after in ready:
            if price <= money:
                money -= price
                left.remove((after, price, key))
        log.append((money, sum(after <= night + 1 for after, _, _ in left)))
    return log
