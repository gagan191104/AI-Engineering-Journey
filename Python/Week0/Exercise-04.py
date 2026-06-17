"""Build 4 — API cost calculator
Write a function calculate_cost(tokens, price_per_1k) that returns the cost as a float. price_per_1k is the price in dollars per 1000 tokens (e.g. 0.002 for GPT-3.5). Write main() that asks for token count and price per 1k tokens, prints "Cost: $X.XXXXXX" to 6 decimal places. GPT-4o charges about $0.005 per 1k tokens."""

def main():
    tokens = int(input("Token count: "))
    price = float(input("Price per 1k tokens ($): "))
    cost = calculate_cost(tokens, price)
    print(f"Cost: ${cost:.6f}")

def calculate_cost(tokens, price_per_1k):
    return (tokens / 1000) * price_per_1k
      # (500 / 1000) * 0.005
main()