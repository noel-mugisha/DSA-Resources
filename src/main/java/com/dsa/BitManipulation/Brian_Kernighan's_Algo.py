def count_bits(n: int) -> int:
    count = 0

    while n:
        n &= n - 1
        count += 1

    return count

# Remember n & (n - 1) clears the rightmost set bit, so if we want to count the number of set bits
# We should clear those set bits using n & (n - 1) until we remain with no set bit, when we remain with no set bit
# It means our number is zero, hence check while n