# A managed portfolio with VGSTX, MAGS and some individual stocks
managed_portfolio = [
    [
        ["NVDA", "AMZN", "AAPL"],  # VWUSX (VGSTX)
        ["MSFT", "AMZN", "AAPL"],  # VWNFX (VGSTX)
        ["GWRE", "WIX", "VNOM"]    # VEXPX (VGSTX)
    ],
    ["AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "TSLA"],  # MAGS
    "AAPL",
    "BRK.B"
]

def count_occurrences(data, target):
    if isinstance(data, str):
        return 1 if data == target else 0
    
    count = 0
    for item in data:
        count += count_occurrences(item, target)
    return count

stock = "AAPL"
overlap = count_occurrences(managed_portfolio, stock)
print(f"{stock} is present in the managed portfolio {overlap} times.")