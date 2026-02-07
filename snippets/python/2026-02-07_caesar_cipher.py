"""Caesar shift that keeps non-letters untouched."""
import string


def shift(text, amount):
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    out = []
    for ch in text:
        if ch in lower:
            out.append(lower[(lower.index(ch) + amount) % 26])
        elif ch in upper:
            out.append(upper[(upper.index(ch) + amount) % 26])
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    sample = "Session revoked at 09:00 UTC"
    encoded = shift(sample, 12)
    print(encoded)
    print(shift(encoded, -12))
# Reviewed 2026-02-07
