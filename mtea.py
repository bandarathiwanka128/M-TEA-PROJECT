# ==============================
# Modified TEA (M-TEA)
# ==============================

from key_schedule import generate_round_keys

NUM_ROUNDS = 32


def mtea_encrypt(v0, v1, master_key):
    """
    Encrypt using Modified TEA (M-TEA)
    """

    round_keys = generate_round_keys(master_key)

    for i in range(NUM_ROUNDS * 2):  # 64 half-rounds
        v0 = (v0 + (
            ((v1 << 4) ^ round_keys[i])
            ^ (v1 + i)
            ^ ((v1 >> 5) + round_keys[(i + 1) % 64])
        )) & 0xFFFFFFFF

        v1 = (v1 + (
            ((v0 << 4) ^ round_keys[(i + 2) % 64])
            ^ (v0 + i)
            ^ ((v0 >> 5) + round_keys[(i + 3) % 64])
        )) & 0xFFFFFFFF

    return v0, v1


def mtea_decrypt(v0, v1, master_key):
    """
    Decrypt M-TEA
    """

    round_keys = generate_round_keys(master_key)

    for i in reversed(range(NUM_ROUNDS * 2)):
        v1 = (v1 - (
            ((v0 << 4) ^ round_keys[(i + 2) % 64])
            ^ (v0 + i)
            ^ ((v0 >> 5) + round_keys[(i + 3) % 64])
        )) & 0xFFFFFFFF

        v0 = (v0 - (
            ((v1 << 4) ^ round_keys[i])
            ^ (v1 + i)
            ^ ((v1 >> 5) + round_keys[(i + 1) % 64])
        )) & 0xFFFFFFFF

    return v0, v1