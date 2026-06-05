# ==============================
# Equivalent Key Test
# ==============================

from mtea import mtea_encrypt
from itertools import permutations, combinations
import random

def test_equivalent_keys(func, key1, key2, plaintext=(0x11111111, 0x22222222)):
    """Test if two keys produce same ciphertext"""
    c1 = func(plaintext[0], plaintext[1], key1)
    c2 = func(plaintext[0], plaintext[1], key2)
    return c1 == c2

def equivalent_key_test(master_key, plaintext, num_samples=10000):
    """
    Find equivalent keys by testing random key variations
    Returns list of keys that produce same ciphertext
    """
    target_ciphertext = mtea_encrypt(plaintext[0], plaintext[1], master_key)
    equivalent_keys = []
    
    for _ in range(num_samples):
        # Generate random key
        test_key = [random.randint(0, 0xFFFFFFFF) for _ in range(4)]
        
        # Test if it produces same ciphertext
        test_ciphertext = mtea_encrypt(plaintext[0], plaintext[1], test_key)
        
        if test_ciphertext == target_ciphertext:
            equivalent_keys.append(test_key)
    
    return equivalent_keys