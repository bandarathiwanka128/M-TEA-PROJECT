# ==============================
# Performance Test
# ==============================

import time
from tea import tea_encrypt
from mtea import mtea_encrypt

def throughput_test(func, key, iterations=100000):
    v0 = 0x12345678
    v1 = 0x9ABCDEF0

    start = time.time()

    for _ in range(iterations):
        v0, v1 = func(v0, v1, key)

    end = time.time()

    total_time = end - start
    return iterations / total_time