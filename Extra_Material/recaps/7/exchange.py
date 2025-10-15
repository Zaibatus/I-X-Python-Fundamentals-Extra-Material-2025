exchange = {
    "BTC": ["USDT", "ETH"],
    "USDT": ["BTC", "ETH"],
    "ETH": ["BTC", "LTC", "USDT", "XRP"],
    "DOGE": ["BTC"],
    "ADA": ["BTC"],
    "XRP": [],
    "LTC": [],
}

visited = []

def has_cycle(current, start):

    visited.append(current)

    for neighbour in exchange[current]:

        # Logic to check if we're back at the start?
        if neighbour == start:
            return True

        if neighbour not in visited:
            if has_cycle(neighbour, start):
                return True
            
    return False


print(has_cycle("XRP", "XRP"))
print(visited)
