"""Sieve of Eratosthenes up to a chosen limit."""


def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for number in range(2, int(limit ** 0.5) + 1):
        if sieve[number]:
            sieve[number * number : limit + 1 : number] = b"\x00" * (
                (limit - number * number) // number + 1
            )
    return [i for i, flag in enumerate(sieve) if flag]


if __name__ == "__main__":
    print(primes_up_to(116)[-5:])
# Reviewed 2026-01-24
