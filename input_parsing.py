"""Input normalization for JSON numeric fields; never silently round values."""
import math


def parse_price(value):
    """Accept integer-valued numbers and integer strings, not booleans."""
    if type(value) not in (str, int, float):
        raise ValueError("price must be an integer")
    if isinstance(value, float) and (not math.isfinite(value) or not value.is_integer()):
        raise ValueError("price must be an integer")
    return int(value)


def parse_percentage(value):
    """Accept numeric values/strings and reject booleans and nonfinite values."""
    if type(value) not in (str, int, float):
        raise ValueError("percentage must be numeric")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("percentage must be finite")
    return number
