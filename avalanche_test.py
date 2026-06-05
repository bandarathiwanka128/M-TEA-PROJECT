# ==============================
# Avalanche Effect Test
# ==============================

from tea import tea_encrypt
from mtea import mtea_encrypt
import random


def bit_difference(a, b):
    """Count different bits between two integers"""
    return bin(a ^ b).count("1")


def avalanche_test(func, key, trials=1000):
    total_bits = 64
    results = []

    for _ in range(trials):
        v0 = random.getrandbits(32)
        v1 = random.getrandbits(32)

        # Encrypt original
        c1 = func(v0, v1, key)

        # Flip 1 bit in plaintext
        v0 ^= 1
        c2 = func(v0, v1, key)

        diff = bit_difference(c1[0], c2[0]) + bit_difference(c1[1], c2[1])

        avalanche = (diff / total_bits) * 100
        results.append(avalanche)

    average = sum(results) / len(results)
    return average, results