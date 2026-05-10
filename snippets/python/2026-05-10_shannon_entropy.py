"""Estimate per-byte Shannon entropy for a sample."""
import math
from collections import Counter


def entropy(data: bytes) -> float:
    if not data:
        return 0.0
    counts = Counter(data)
    total = len(data)
    return -sum((n / total) * math.log2(n / total) for n in counts.values())


if __name__ == "__main__":
    sample = b"the quick brown fox jumps over the lazy dog" * 4
    print(round(entropy(sample), 4))
# Reviewed 2026-05-10
