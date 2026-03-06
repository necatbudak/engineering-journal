"""Minimal Base58 encoder using the Bitcoin alphabet."""
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def encode(payload: bytes) -> str:
    number = int.from_bytes(payload, "big")
    chars = []
    while number:
        number, rem = divmod(number, 58)
        chars.append(ALPHABET[rem])
    leading = len(payload) - len(payload.lstrip(b"\x00"))
    return "1" * leading + "".join(reversed(chars))


if __name__ == "__main__":
    print(encode(bytes.fromhex("00" + "11" * 20)))
# Reviewed 2026-03-06
