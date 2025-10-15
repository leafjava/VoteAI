import re
from decimal import Decimal


def parse_deposit_message(message: str) -> Decimal:
    """
    Extract a numeric amount from a natural-language message.
    Examples supported:
      - "存入100"
      - "请帮我存入 123.45 元"
      - "deposit 0.5"
    Returns Decimal for monetary precision. Raises ValueError if not found.
    """
    if not isinstance(message, str):
        raise ValueError("message must be a string")

    # Find first number (supports integers and decimals)
    number_match = re.search(r"([0-9]+(?:\.[0-9]+)?)", message)
    if not number_match:
        raise ValueError("No amount found in message")

    amount_str = number_match.group(1)
    return Decimal(amount_str)


