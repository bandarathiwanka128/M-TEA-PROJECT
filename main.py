# ==============================
# M-TEA PROJECT - MAIN RUNNER
# ==============================
# This script runs all comparisons between TEA and M-TEA

import csv
from test_vectors import MASTER_KEY, PLAINTEXT
from tea import tea_encrypt, tea_decrypt
from mtea import mtea_encrypt, mtea_decrypt
from avalanche_test import avalanche_test
from differential_test import differential_analysis
from throughput_test import throughput_test
from equivalent_key_test import equivalent_key_test
from graphs import plot_avalanche, plot_differential, plot_throughput

def print_header(title):
    """Print section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def step1_basic_encryption():
    """Step 1: Run TEA encryption (baseline)"""
    print_header("STEP 1: BASELINE TEA ENCRYPTION")
    
    print(f"\n📝 Master Key: {[hex(k) for k in MASTER_KEY]}")
    print(f"📝 Plaintext: {[hex(p) for p in PLAINTEXT]}")
    
    # TEA Encryption
    c0, c1 = tea_encrypt(PLAINTEXT[0], PLAINTEXT[1], MASTER_KEY)
    print(f"\n✅ TEA Ciphertext: {hex(c0)}, {hex(c1)}")
    
    # TEA Decryption (verification)
    p0, p1 = tea_decrypt(c0, c1, MASTER_KEY)
    print(f"✅ TEA Decrypted:  {hex(p0)}, {hex(p1)}")
    
    assert (p0, p1) == PLAINTEXT, "TEA decryption failed!"
    print("✓ TEA encryption/decryption verified!")
    
    return (c0, c1)

def step2_mtea_encryption():
    """Step 2: Run M-TEA encryption (improved)"""
    print_header("STEP 2: IMPROVED M-TEA ENCRYPTION")
    
    print(f"\n📝 Master Key: {[hex(k) for k in MASTER_KEY]}")
    print(f"📝 Plaintext: {[hex(p) for p in PLAINTEXT]}")
    
    # M-TEA Encryption
    c0, c1 = mtea_encrypt(PLAINTEXT[0], PLAINTEXT[1], MASTER_KEY)
    print(f"\n✅ M-TEA Ciphertext: {hex(c0)}, {hex(c1)}")
    
    # M-TEA Decryption (verification)
    p0, p1 = mtea_decrypt(c0, c1, MASTER_KEY)
    print(f"✅ M-TEA Decrypted:  {hex(p0)}, {hex(p1)}")
    
    assert (p0, p1) == PLAINTEXT, "M-TEA decryption failed!"
    print("✓ M-TEA encryption/decryption verified!")
    
    return (c0, c1)

def step3_avalanche_test():
    """Step 3: Test Avalanche Effect"""
    print_header("STEP 3: AVALANCHE EFFECT TEST")
    print("Testing how 1-bit plaintext change affects output...")
    
    print("\n📊 Running TEA avalanche test (1000 trials)...")
    tea_avg, tea_dist = avalanche_test(tea_encrypt, MASTER_KEY, trials=1000)
    print(f"   ✓ TEA Average bit flip: {tea_avg:.2f}/64 bits ({tea_avg/64*100:.1f}%)")
    
    print("\n📊 Running M-TEA avalanche test (1000 trials)...")
    mtea_avg, mtea_dist = avalanche_test(mtea_encrypt, MASTER_KEY, trials=1000)
    print(f"   ✓ M-TEA Average bit flip: {mtea_avg:.2f}/64 bits ({mtea_avg/64*100:.1f}%)")
    
    print(f"\n📈 M-TEA vs TEA: {mtea_avg - tea_avg:+.2f} bits difference")
    
    # Save results
    with open("results/avalanche.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Algorithm", "Average Bits Flipped", "Percentage"])
        writer.writerow(["TEA", tea_avg, tea_avg/64*100])
        writer.writerow(["M-TEA", mtea_avg, mtea_avg/64*100])
    
    # Generate plot
    plot_avalanche(tea_dist, mtea_dist)
    print("\n✓ Avalanche results saved to results/avalanche.csv")
    print("✓ Avalanche graph saved to results/avalanche.png")

def step4_differential_test():
    """Step 4: Test Differential Propagation"""
    print_header("STEP 4: DIFFERENTIAL PROPAGATION TEST")
    print("Tracking 1-bit difference through 32 rounds...")
    
    print("\n📊 Running differential analysis...")
    diff_progress = differential_analysis(MASTER_KEY)
    
    avg_diff = sum(diff_progress) / len(diff_progress)
    print(f"   ✓ Average bits affected per round: {avg_diff:.2f}/64")
    print(f"   ✓ Differential spread (rounds): {diff_progress[:5]}...")
    
    # Save results
    with open("results/differential.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Round", "Bits Affected"])
        for round_num, bits in enumerate(diff_progress, 1):
            writer.writerow([round_num, bits])
    
    # Generate plot
    plot_differential(diff_progress)
    print("\n✓ Differential results saved to results/differential.csv")
    print("✓ Differential graph saved to results/differential.png")

def step5_throughput_test():
    """Step 5: Speed Comparison"""
    print_header("STEP 5: SPEED COMPARISON TEST")
    print("Encrypting 100,000 blocks...")
    
    print("\n⏱️  TEA throughput test...")
    tea_throughput = throughput_test(tea_encrypt, MASTER_KEY, iterations=100000)
    print(f"   ✓ TEA: {tea_throughput:.0f} encryptions/sec")
    
    print("\n⏱️  M-TEA throughput test...")
    mtea_throughput = throughput_test(mtea_encrypt, MASTER_KEY, iterations=100000)
    print(f"   ✓ M-TEA: {mtea_throughput:.0f} encryptions/sec")
    
    speedup = mtea_throughput / tea_throughput
    print(f"\n📈 M-TEA/TEA speedup ratio: {speedup:.2f}x")
    
    # Save results
    with open("results/throughput.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Algorithm", "Encryptions/sec"])
        writer.writerow(["TEA", tea_throughput])
        writer.writerow(["M-TEA", mtea_throughput])
    
    # Generate plot
    plot_throughput([tea_throughput, mtea_throughput])
    print("\n✓ Throughput results saved to results/throughput.csv")
    print("✓ Throughput graph saved to results/throughput.png")

def step6_equivalent_keys():
    """Step 6: Equivalent Key Detection"""
    print_header("STEP 6: EQUIVALENT KEY TEST")
    print("Testing for equivalent keys...")
    
    equivalent_keys = equivalent_key_test(MASTER_KEY, PLAINTEXT)
    
    if equivalent_keys:
        print(f"\n⚠️  Found {len(equivalent_keys)} equivalent key(s):")
        for key in equivalent_keys[:5]:  # Show first 5
            print(f"   - {[hex(k) for k in key]}")
        if len(equivalent_keys) > 5:
            print(f"   ... and {len(equivalent_keys) - 5} more")
    else:
        print("\n✅ No equivalent keys found!")
    
    print(f"\n✓ Total equivalent keys detected: {len(equivalent_keys)}")

def print_summary():
    """Print final summary"""
    print_header("SUMMARY & RESULTS")
    
    print("""
✅ All tests completed!

📊 RESULTS FILES:
   - results/avalanche.csv      → Avalanche effect comparison
   - results/differential.csv   → Differential propagation data
   - results/throughput.csv     → Speed comparison
   
📈 GRAPHS GENERATED:
   - results/avalanche.png      → Avalanche distribution plot
   - results/differential.png   → Differential propagation graph
   - results/throughput.png     → Speed comparison chart
   
📋 INTERPRETATION:
   1. Avalanche Effect: Higher % = better (closer to 50% is ideal)
   2. Differential: Should spread to many bits quickly
   3. Throughput: Speed in encryptions/second
   4. Equivalent Keys: Should be minimal for security
    """)

def main():
    """Main execution"""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║          M-TEA PROJECT - COMPLETE COMPARISON              ║")
    print("║   Testing Modified TEA vs Original TEA Implementation      ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    try:
        # Step 1: Basic encryption
        step1_basic_encryption()
        
        # Step 2: M-TEA encryption
        step2_mtea_encryption()
        
        # Step 3: Avalanche test
        step3_avalanche_test()
        
        # Step 4: Differential test
        step4_differential_test()
        
        # Step 5: Throughput test
        step5_throughput_test()
        
        # Step 6: Equivalent keys
        step6_equivalent_keys()
        
        # Print summary
        print_summary()
        
        print("\n✅ PROJECT COMPLETE!\n")
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
