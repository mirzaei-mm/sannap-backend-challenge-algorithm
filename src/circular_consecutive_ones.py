
def has_circular_k_ones(bits: str, k: int = 4) -> bool:

    n = len(bits)
    if k <= 0:
        return True
    if n < k:
        return False
    if "0" not in bits:
        return n >= k

    leading = len(bits) - len(bits.lstrip("1"))
    trailing = len(bits) - len(bits.rstrip("1"))
    wrap_run = leading + trailing

    best = current = 0
    for c in bits:
        current = current + 1 if c == "1" else 0
        best = max(best, current)

    return max(best, wrap_run) >= k
