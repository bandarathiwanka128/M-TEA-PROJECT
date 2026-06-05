# ==============================
# Differential Propagation Test
# ==============================

from mtea import mtea_encrypt
import random

def differential_analysis(master_key):
    v0 = random.getrandbits(32)
    v1 = random.getrandbits(32)

    v0_2 = v0 ^ 1  # 1-bit difference
    v1_2 = v1

    diff_progress = []

    for i in range(32):
        c1 = mtea_encrypt(v0, v1_2, master_key)
        c2 = mtea_encrypt(v0_2, v1_2, master_key)

        diff = bin(c1[0] ^ c2[0]).count("1") + bin(c1[1] ^ c2[1]).count("1")
        diff_progress.append(diff)
        
        # Propagate difference to next round
        v0 = c1[0]
        v0_2 = c2[0]
        v1_2 = c1[1]

    return diff_progress