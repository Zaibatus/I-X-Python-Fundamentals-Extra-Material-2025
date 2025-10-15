import heapq

exchange = {
    'Binance': {'Coinbase': 200, 'Kraken': 45, 'FTX': 35, 'Gemini': 180},
    'Coinbase': {'Binance': 190, 'Kraken': 40, 'FTX': 30, 'Gemini': 170},
    'Kraken': {'Binance': 90, 'Coinbase': 85, 'FTX': 95, 'Gemini': 40},
    'FTX': {'Binance': 80, 'Coinbase': 75, 'Kraken': 90, 'Gemini': 110},
    'Gemini': {'Binance': 175, 'Coinbase': 165, 'Kraken': 55, 'FTX': 105}
}

def get_lowest_fees(start):
    """
    Find lowest fee routes to an exchange.

    Args:
        start (str): The starting exchange name.

    Returns:
        dict: Exchange names and the lowest fees to reach them from the starting exchange.
    """
    distances = {node: float('inf') for node in exchange}
    distances[start] = 0
    heap = []  # (cost, node)
    heapq.heappush(heap, (0, start))
    
    while heap:
        current_cost, current_node = heapq.heappop(heap)
        
        for neighbour, cost in exchange[current_node].items():
            new_dist = current_cost + cost
            if new_dist < distances[neighbour]:
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))


    return distances


src, dest = "Gemini", "Coinbase"
distances = get_lowest_fees(src)
print(f"Fee from {src} to {dest}: {distances[dest]}")