# ==============================
# Original Tiny Encryption Algorithm (TEA)
# ==============================

DELTA = 0x9E3779B9  # Constant used in TEA
NUM_ROUNDS = 32     # 32 cycles = 64 Feistel rounds

def tea_encrypt(v0, v1, key):
    """
    Encrypt 64-bit block using TEA
    v0, v1 -> 32-bit halves of plaintext
    key -> 4x32-bit key list
    """

    sum_ = 0

    for _ in range(NUM_ROUNDS):
        sum_ = (sum_ + DELTA) & 0xFFFFFFFF

        v0 = (v0 + (((v1 << 4) + key[0]) ^ (v1 + sum_) ^ ((v1 >> 5) + key[1]))) & 0xFFFFFFFF
        v1 = (v1 + (((v0 << 4) + key[2]) ^ (v0 + sum_) ^ ((v0 >> 5) + key[3]))) & 0xFFFFFFFF

    return v0, v1


def tea_decrypt(v0, v1, key):
    """
    Decrypt TEA ciphertext
    """

    sum_ = (DELTA * NUM_ROUNDS) & 0xFFFFFFFF

    for _ in range(NUM_ROUNDS):
        v1 = (v1 - (((v0 << 4) + key[2]) ^ (v0 + sum_) ^ ((v0 >> 5) + key[3]))) & 0xFFFFFFFF
        v0 = (v0 - (((v1 << 4) + key[0]) ^ (v1 + sum_) ^ ((v1 >> 5) + key[1]))) & 0xFFFFFFFF

        sum_ = (sum_ - DELTA) & 0xFFFFFFFF

    return v0, v1