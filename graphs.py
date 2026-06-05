# ==============================
# Graph Plotting
# ==============================

import matplotlib.pyplot as plt
import os

def ensure_results_dir():
    """Ensure results directory exists"""
    if not os.path.exists("results"):
        os.makedirs("results")

def plot_avalanche(tea_dist, mtea_dist):
    """Plot avalanche effect comparison"""
    ensure_results_dir()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Histograms
    ax1.hist(tea_dist, bins=20, alpha=0.7, label='TEA', color='blue')
    ax1.hist(mtea_dist, bins=20, alpha=0.7, label='M-TEA', color='red')
    ax1.set_xlabel('Bits Flipped')
    ax1.set_ylabel('Frequency')
    ax1.set_title('Avalanche Effect Distribution')
    ax1.legend()
    ax1.axvline(32, color='green', linestyle='--', label='Ideal (50%)')
    
    # Box plot
    ax2.boxplot([tea_dist, mtea_dist], labels=['TEA', 'M-TEA'])
    ax2.set_ylabel('Bits Flipped')
    ax2.set_title('Avalanche Effect Box Plot')
    ax2.axhline(32, color='green', linestyle='--', label='Ideal (50%)')
    
    plt.tight_layout()
    plt.savefig('results/avalanche.png', dpi=100)
    plt.close()

def plot_differential(diff_progress):
    """Plot differential propagation"""
    ensure_results_dir()
    
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, len(diff_progress) + 1), diff_progress, marker='o', color='red')
    plt.axhline(32, color='green', linestyle='--', label='Ideal spread (50%)')
    plt.xlabel('Round')
    plt.ylabel('Bits Affected')
    plt.title('Differential Propagation Through Rounds')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('results/differential.png', dpi=100)
    plt.close()

def plot_throughput(throughputs):
    """Plot throughput comparison"""
    ensure_results_dir()
    
    algorithms = ['TEA', 'M-TEA']
    colors = ['blue', 'red']
    
    fig, ax = plt.subplots(figsize=(8, 6))
    bars = ax.bar(algorithms, throughputs, color=colors, alpha=0.7)
    
    # Add value labels on bars
    for bar, val in zip(bars, throughputs):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.0f}',
                ha='center', va='bottom')
    
    ax.set_ylabel('Encryptions/second')
    ax.set_title('Throughput Comparison')
    plt.tight_layout()
    plt.savefig('results/throughput.png', dpi=100)
    plt.close()