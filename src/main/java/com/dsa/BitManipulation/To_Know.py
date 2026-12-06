def is_bit_set(n: int, i: int) -> bool:
    return bool(n & (1 << i))

def set_bit(n: int, i: int) -> int:
    return n | (1 << i)

def clear_bit(n: int, i: int) -> int:
    return n & ~(1 << i)

def toggle_bit(n: int, i: int) -> int:
    return n ^ (1 << i)

def create_range_mask(l: int, r: int) -> int:
    return ((1 << (r - l + 1)) - 1) << l

# Find the number of different bits between 2 nums with same bit length
def hamming_distance(x: int, y: int) -> int:
    return (x ^ y).bit_count()

def is_odd(n: int) -> bool:
    return (n & 1) == 1
