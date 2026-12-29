import re
from math import isfinite


def safe_int_or_none(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def safe_float_or_none(value, force_finite=True):
    try:
        num = float(value)
    except (ValueError, TypeError):
        return None

    if force_finite and not isfinite(num):
        return None

    return num


def natural_key(text):
    """Sort numbers in a text as numbers: `Java 8` before `Java 10`."""
    return [int(part) if part.isdecimal() else part for part in re.split(r'(\d+)', text.casefold())]
