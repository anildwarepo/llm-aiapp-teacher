from aikit.cost import PRICES, cost_of

# A homework helper: each question sends 1500 tokens and gets 300 back
calls = 200 * 5 * 20  # students x questions x school days
print(f"{calls:,} calls a month")

for model in PRICES:
    monthly = cost_of(model, 1500, 300) * calls
    print(f"  {model:<20}${monthly:>10,.2f}")

# TRY IT: what happens if you send whole books (100,000 tokens) with each question?
