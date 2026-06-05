# ==============================
# Modified Key Schedule (M-TEA)
# ==============================

DELTA = 0x9E3779B9


def rotl(x, n):
    """Left rotate 32-bit integer"""
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


def generate_round_keys(master_key):
    """
    Generate 64 unique round keys from 128-bit master key
    master_key = [K0, K1, K2, K3]
    """

    round_keys = []

    for i in range(64):
        # Mix key parts using rotation + XOR + constant
        k = (
            rotl(master_key[i % 4], i % 32)
            ^ (DELTA * (i + 1))
            ^ (0xA5A5A5A5 + i)
        ) & 0xFFFFFFFF

        round_keys.append(k)

    return round_keys