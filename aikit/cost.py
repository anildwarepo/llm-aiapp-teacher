"""What does a call cost? (Lesson 10)

Dollars for ONE MILLION tokens: (input, output).
Checked in December 2026. Prices change, so look at your provider's price page.
"""

PRICES = {
    "practice-model": (0.0, 0.0),
    "gpt-6-luna": (0.10, 0.50),
    "gpt-6-sol": (2.00, 10.00),
    "gpt-6-astra": (10.00, 50.00),
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-opus-5-6": (4.00, 20.00),
    "llama3.2": (0.0, 0.0),
}


def cost_of(model, input_tokens, output_tokens):
    """Dollars for one call, or None if we don't know the price."""
    if model not in PRICES:
        return None
    input_price, output_price = PRICES[model]
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000
