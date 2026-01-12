"""Iterative binary search over a sorted list."""


def find(items, wanted):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == wanted:
            return mid
        if items[mid] < wanted:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


if __name__ == "__main__":
    values = [1, 3, 5, 7, 11, 13, 13]
    print(find(values, 13))
# Reviewed 2026-01-12
