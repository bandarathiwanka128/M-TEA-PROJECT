# ==============================
# M-TEA PROJECT - GUI DASHBOARD
# ==============================

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
from test_vectors import MASTER_KEY, PLAINTEXT
from tea import tea_encrypt, tea_decrypt
from mtea import mtea_encrypt, mtea_decrypt
from avalanche_test import avalanche_test
from differential_test import differential_analysis
from throughput_test import throughput_test
from equivalent_key_test import equivalent_key_test
from graphs import plot_avalanche, plot_differential, plot_throughput


class M_TEA_UI:
    def __init__(self, root):
        self.root = root
        self.root.title("M-TEA Encryption Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")
        
        # Configure style
        self.setup_styles()
        
        # Create main layout
        self.create_widgets()
        
        self.running = False
    
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), background='#f0f0f0')
        style.configure('Subtitle.TLabel', font=('Arial', 12, 'bold'), background='#f0f0f0')
        style.configure('Normal.TLabel', font=('Arial', 10), background='#f0f0f0')
        
        style.configure('Action.TButton', font=('Arial', 10, 'bold'))
        style.configure('Test.TButton', font=('Arial', 10, 'bold'))
        
    def create_widgets(self):
        """Create all UI elements"""
        
        # Main container with notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Encryption
        self.create_encryption_tab()
        
        # Tab 2: Tests
        self.create_tests_tab()
        
        # Tab 3: Results
        self.create_results_tab()
    
    def create_encryption_tab(self):
        """Create encryption control panel"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="🔐 Encryption")
        
        # Title
        title = ttk.Label(tab, text="Encryption Control Panel", style='Title.TLabel')
        title.pack(pady=10)
        
        # Main container
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Input
        left_panel = ttk.LabelFrame(main_frame, text="📝 Input Section", padding=10)
        left_panel.pack(side='left', fill='both', expand=True, padx=5)
        
        # Plaintext input
        ttk.Label(left_panel, text="Plaintext (Hex):", style='Subtitle.TLabel').pack(anchor='w')
        self.plaintext_entry = ttk.Entry(left_panel, width=40, font=('Arial', 10))
        self.plaintext_entry.insert(0, f"{hex(PLAINTEXT[0])}, {hex(PLAINTEXT[1])}")
        self.plaintext_entry.pack(fill='x', pady=5)
        
        # Key input
        ttk.Label(left_panel, text="Key (4x 32-bit Hex):", style='Subtitle.TLabel').pack(anchor='w', pady=(10, 0))
        self.key_entry = ttk.Entry(left_panel, width=40, font=('Arial', 10))
        self.key_entry.insert(0, f"{[hex(k) for k in MASTER_KEY]}")
        self.key_entry.pack(fill='x', pady=5)
        
        # Info
        info_text = """📌 Input Format:
• Plaintext: "0x11111111, 0x22222222"
• Key: "['0xa56babcd', '0xffff', '0x12345678', '0x87654321']"
        """
        ttk.Label(left_panel, text=info_text, style='Normal.TLabel', justify='left').pack(anchor='w', pady=10)
        
        # Right panel - Controls
        right_panel = ttk.LabelFrame(main_frame, text="🔘 Actions", padding=10)
        right_panel.pack(side='right', fill='both', expand=True, padx=5)
        
        # TEA Encrypt button
        btn_tea = ttk.Button(
            right_panel,
            text="🔐 Encrypt with TEA",
            command=self.encrypt_tea,
            style='Action.TButton'
        )
        btn_tea.pack(fill='x', pady=5)
        
        # M-TEA Encrypt button
        btn_mtea = ttk.Button(
            right_panel,
            text="🔐 Encrypt with M-TEA",
            command=self.encrypt_mtea,
            style='Action.TButton'
        )
        btn_mtea.pack(fill='x', pady=5)
        
        # Decrypt TEA button
        btn_decrypt_tea = ttk.Button(
            right_panel,
            text="🔓 Decrypt (TEA)",
            command=self.decrypt_tea,
            style='Action.TButton'
        )
        btn_decrypt_tea.pack(fill='x', pady=5)
        
        # Decrypt M-TEA button
        btn_decrypt_mtea = ttk.Button(
            right_panel,
            text="🔓 Decrypt (M-TEA)",
            command=self.decrypt_mtea,
            style='Action.TButton'
        )
        btn_decrypt_mtea.pack(fill='x', pady=5)
        
        # Output
        ttk.Label(right_panel, text="Output:", style='Subtitle.TLabel').pack(anchor='w', pady=(10, 0))
        self.output_text = scrolledtext.ScrolledText(right_panel, height=8, width=40, font=('Courier', 9))
        self.output_text.pack(fill='both', expand=True, pady=5)
        
        # Clear button
        ttk.Button(right_panel, text="Clear", command=self.clear_output).pack(fill='x', pady=5)
    
    def create_tests_tab(self):
        """Create tests control panel"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="📊 Tests")
        
        # Title
        title = ttk.Label(tab, text="Security Tests & Analysis", style='Title.TLabel')
        title.pack(pady=10)
        
        # Main container
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Test buttons panel
        test_panel = ttk.LabelFrame(main_frame, text="🧪 Run Tests", padding=10)
        test_panel.pack(side='left', fill='both', expand=True, padx=5)
        
        # Avalanche test
        btn_avalanche = ttk.Button(
            test_panel,
            text="📈 Run Avalanche Test",
            command=lambda: self.run_test_threaded(self.run_avalanche_test),
            style='Test.TButton'
        )
        btn_avalanche.pack(fill='x', pady=5)
        
        # Differential test
        btn_differential = ttk.Button(
            test_panel,
            text="📊 Run Differential Test",
            command=lambda: self.run_test_threaded(self.run_differential_test),
            style='Test.TButton'
        )
        btn_differential.pack(fill='x', pady=5)
        
        # Throughput test
        btn_throughput = ttk.Button(
            test_panel,
            text="⏱️ Run Throughput Test",
            command=lambda: self.run_test_threaded(self.run_throughput_test),
            style='Test.TButton'
        )
        btn_throughput.pack(fill='x', pady=5)
        
        # Equivalent key test
        btn_equiv = ttk.Button(
            test_panel,
            text="🔑 Run Equivalent Key Test",
            command=lambda: self.run_test_threaded(self.run_equivalent_key_test),
            style='Test.TButton'
        )
        btn_equiv.pack(fill='x', pady=5)
        
        # Run all tests
        btn_all = ttk.Button(
            test_panel,
            text="🚀 Run All Tests",
            command=lambda: self.run_test_threaded(self.run_all_tests),
            style='Test.TButton'
        )
        btn_all.pack(fill='x', pady=5)
        
        # Status bar
        ttk.Label(test_panel, text="Status:", style='Subtitle.TLabel').pack(anchor='w', pady=(10, 0))
        self.status_text = scrolledtext.ScrolledText(test_panel, height=10, width=40, font=('Courier', 9))
        self.status_text.pack(fill='both', expand=True, pady=5)
        
        # Results panel
        results_panel = ttk.LabelFrame(main_frame, text="📋 Results", padding=10)
        results_panel.pack(side='right', fill='both', expand=True, padx=5)
        
        self.results_text = scrolledtext.ScrolledText(results_panel, height=25, width=50, font=('Courier', 9))
        self.results_text.pack(fill='both', expand=True, pady=5)
        
        # Clear button
        ttk.Button(results_panel, text="Clear Results", command=self.clear_results).pack(fill='x', pady=5)
    
    def create_results_tab(self):
        """Create results display tab"""
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="📈 Results & Graphs")
        
        # Title
        title = ttk.Label(tab, text="Results & Visualization", style='Title.TLabel')
        title.pack(pady=10)
        
        # Main container
        main_frame = ttk.Frame(tab)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Buttons panel
        btn_panel = ttk.Frame(main_frame)
        btn_panel.pack(fill='x', pady=5)
        
        ttk.Button(
            btn_panel,
            text="📊 View Avalanche Graph",
            command=self.view_avalanche_graph
        ).pack(side='left', padx=5)
        
        ttk.Button(
            btn_panel,
            text="📈 View Differential Graph",
            command=self.view_differential_graph
        ).pack(side='left', padx=5)
        
        ttk.Button(
            btn_panel,
            text="⏱️ View Throughput Graph",
            command=self.view_throughput_graph
        ).pack(side='left', padx=5)
        
        # Summary panel
        summary_panel = ttk.LabelFrame(main_frame, text="📋 Summary", padding=10)
        summary_panel.pack(fill='both', expand=True, pady=5)
        
        self.summary_text = scrolledtext.ScrolledText(summary_panel, height=30, width=80, font=('Courier', 10))
        self.summary_text.pack(fill='both', expand=True, pady=5)
        
        # Load summary
        self.load_summary()
    
    # ==================== ENCRYPTION FUNCTIONS ====================
    
    def parse_plaintext(self):
        """Parse plaintext from input"""
        try:
            text = self.plaintext_entry.get()
            parts = text.replace('0x', '').replace(' ', '').split(',')
            return int(parts[0], 16), int(parts[1], 16)
        except:
            messagebox.showerror("Error", "Invalid plaintext format!")
            return None
    
    def parse_key(self):
        """Parse key from input"""
        try:
            text = self.key_entry.get()
            # Try parsing as list
            text = text.replace('[', '').replace(']', '').replace("'", '').replace(' ', '')
            parts = text.split(',')
            return [int(p, 16) for p in parts[:4]]
        except:
            messagebox.showerror("Error", "Invalid key format!")
            return None
    
    def encrypt_tea(self):
        """Encrypt using TEA"""
        plaintext = self.parse_plaintext()
        key = self.parse_key()
        
        if plaintext and key:
            try:
                c0, c1 = tea_encrypt(plaintext[0], plaintext[1], key)
                output = f"✅ TEA Encryption\n"
                output += f"Plaintext:  {hex(plaintext[0])}, {hex(plaintext[1])}\n"
                output += f"Ciphertext: {hex(c0)}, {hex(c1)}\n"
                self.output_text.insert('end', output + "\n")
                self.output_text.see('end')
            except Exception as e:
                messagebox.showerror("Error", f"Encryption failed: {e}")
    
    def encrypt_mtea(self):
        """Encrypt using M-TEA"""
        plaintext = self.parse_plaintext()
        key = self.parse_key()
        
        if plaintext and key:
            try:
                c0, c1 = mtea_encrypt(plaintext[0], plaintext[1], key)
                output = f"✅ M-TEA Encryption\n"
                output += f"Plaintext:  {hex(plaintext[0])}, {hex(plaintext[1])}\n"
                output += f"Ciphertext: {hex(c0)}, {hex(c1)}\n"
                self.output_text.insert('end', output + "\n")
                self.output_text.see('end')
            except Exception as e:
                messagebox.showerror("Error", f"Encryption failed: {e}")
    
    def decrypt_tea(self):
        """Decrypt using TEA"""
        plaintext = self.parse_plaintext()
        key = self.parse_key()
        
        if plaintext and key:
            try:
                # Treat plaintext as ciphertext
                p0, p1 = tea_decrypt(plaintext[0], plaintext[1], key)
                output = f"✅ TEA Decryption\n"
                output += f"Ciphertext: {hex(plaintext[0])}, {hex(plaintext[1])}\n"
                output += f"Plaintext:  {hex(p0)}, {hex(p1)}\n"
                self.output_text.insert('end', output + "\n")
                self.output_text.see('end')
            except Exception as e:
                messagebox.showerror("Error", f"Decryption failed: {e}")
    
    def decrypt_mtea(self):
        """Decrypt using M-TEA"""
        plaintext = self.parse_plaintext()
        key = self.parse_key()
        
        if plaintext and key:
            try:
                # Treat plaintext as ciphertext
                p0, p1 = mtea_decrypt(plaintext[0], plaintext[1], key)
                output = f"✅ M-TEA Decryption\n"
                output += f"Ciphertext: {hex(plaintext[0])}, {hex(plaintext[1])}\n"
                output += f"Plaintext:  {hex(p0)}, {hex(p1)}\n"
                self.output_text.insert('end', output + "\n")
                self.output_text.see('end')
            except Exception as e:
                messagebox.showerror("Error", f"Decryption failed: {e}")
    
    def clear_output(self):
        """Clear output text"""
        self.output_text.delete('1.0', 'end')
    
    # ==================== TEST FUNCTIONS ====================
    
    def run_test_threaded(self, test_func):
        """Run test in separate thread to avoid freezing UI"""
        if self.running:
            messagebox.showwarning("Warning", "A test is already running!")
            return
        
        thread = threading.Thread(target=test_func)
        thread.daemon = True
        thread.start()
    
    def log_status(self, message):
        """Log message to status text"""
        self.status_text.insert('end', message + "\n")
        self.status_text.see('end')
        self.root.update()
    
    def log_result(self, message):
        """Log message to results text"""
        self.results_text.insert('end', message + "\n")
        self.results_text.see('end')
        self.root.update()
    
    def run_avalanche_test(self):
        """Run avalanche test"""
        self.running = True
        try:
            self.log_status("🔄 Running avalanche test...")
            
            key = self.parse_key() or MASTER_KEY
            
            self.log_status("   TEA avalanche (1000 trials)...")
            tea_avg, tea_dist = avalanche_test(tea_encrypt, key, trials=1000)
            
            self.log_status("   M-TEA avalanche (1000 trials)...")
            mtea_avg, mtea_dist = avalanche_test(mtea_encrypt, key, trials=1000)
            
            self.log_status("✅ Avalanche test complete!\n")
            
            # Log results
            self.log_result("=" * 50)
            self.log_result("AVALANCHE EFFECT TEST RESULTS")
            self.log_result("=" * 50)
            self.log_result(f"TEA Average:  {tea_avg:.2f} bits ({tea_avg/64*100:.1f}%)")
            self.log_result(f"M-TEA Average: {mtea_avg:.2f} bits ({mtea_avg/64*100:.1f}%)")
            self.log_result(f"Difference:   {mtea_avg - tea_avg:+.2f} bits")
            self.log_result(f"Status: {'✅ M-TEA Better' if mtea_avg > tea_avg else '⚠️ TEA Better'}")
            self.log_result("")
            
            # Generate graph
            plot_avalanche(tea_dist, mtea_dist)
            self.log_status("📊 Graph saved to results/avalanche.png")
            
        except Exception as e:
            self.log_status(f"❌ Error: {e}\n")
        finally:
            self.running = False
    
    def run_differential_test(self):
        """Run differential test"""
        self.running = True
        try:
            self.log_status("🔄 Running differential propagation test...")
            
            key = self.parse_key() or MASTER_KEY
            
            diff_progress = differential_analysis(key)
            
            self.log_status("✅ Differential test complete!\n")
            
            # Log results
            self.log_result("=" * 50)
            self.log_result("DIFFERENTIAL PROPAGATION TEST RESULTS")
            self.log_result("=" * 50)
            avg_diff = sum(diff_progress) / len(diff_progress)
            self.log_result(f"Average bits affected per round: {avg_diff:.2f}/64")
            self.log_result(f"First 5 rounds: {diff_progress[:5]}")
            self.log_result(f"Last 5 rounds:  {diff_progress[-5:]}")
            self.log_result("")
            
            # Generate graph
            plot_differential(diff_progress)
            self.log_status("📊 Graph saved to results/differential.png")
            
        except Exception as e:
            self.log_status(f"❌ Error: {e}\n")
        finally:
            self.running = False
    
    def run_throughput_test(self):
        """Run throughput test"""
        self.running = True
        try:
            self.log_status("🔄 Running throughput test (100K iterations)...")
            
            key = self.parse_key() or MASTER_KEY
            
            self.log_status("   TEA throughput...")
            tea_speed = throughput_test(tea_encrypt, key, iterations=100000)
            
            self.log_status("   M-TEA throughput...")
            mtea_speed = throughput_test(mtea_encrypt, key, iterations=100000)
            
            self.log_status("✅ Throughput test complete!\n")
            
            # Log results
            self.log_result("=" * 50)
            self.log_result("THROUGHPUT TEST RESULTS")
            self.log_result("=" * 50)
            self.log_result(f"TEA:   {tea_speed:.0f} encryptions/sec")
            self.log_result(f"M-TEA: {mtea_speed:.0f} encryptions/sec")
            self.log_result(f"Ratio (M-TEA/TEA): {mtea_speed/tea_speed:.2f}x")
            self.log_result("")
            
            # Generate graph
            plot_throughput([tea_speed, mtea_speed])
            self.log_status("📊 Graph saved to results/throughput.png")
            
        except Exception as e:
            self.log_status(f"❌ Error: {e}\n")
        finally:
            self.running = False
    
    def run_equivalent_key_test(self):
        """Run equivalent key test"""
        self.running = True
        try:
            self.log_status("🔄 Running equivalent key test (10K samples)...")
            
            key = self.parse_key() or MASTER_KEY
            plaintext = self.parse_plaintext() or PLAINTEXT
            
            equiv_keys = equivalent_key_test(key, plaintext, num_samples=10000)
            
            self.log_status("✅ Equivalent key test complete!\n")
            
            # Log results
            self.log_result("=" * 50)
            self.log_result("EQUIVALENT KEY TEST RESULTS")
            self.log_result("=" * 50)
            self.log_result(f"Samples tested: 10,000")
            self.log_result(f"Equivalent keys found: {len(equiv_keys)}")
            if equiv_keys:
                self.log_result(f"Status: ⚠️ Found equivalent keys (security concern)")
                for i, ek in enumerate(equiv_keys[:5], 1):
                    self.log_result(f"  Key {i}: {[hex(k) for k in ek]}")
                if len(equiv_keys) > 5:
                    self.log_result(f"  ... and {len(equiv_keys) - 5} more")
            else:
                self.log_result(f"Status: ✅ No equivalent keys found (secure!)")
            self.log_result("")
            
        except Exception as e:
            self.log_status(f"❌ Error: {e}\n")
        finally:
            self.running = False
    
    def run_all_tests(self):
        """Run all tests sequentially"""
        self.running = True
        try:
            self.log_status("🚀 Starting all tests...\n")
            self.results_text.delete('1.0', 'end')
            
            # Avalanche
            self.run_avalanche_test()
            while self.running:
                time.sleep(0.1)
            self.running = True
            
            # Differential
            self.run_differential_test()
            while self.running:
                time.sleep(0.1)
            self.running = True
            
            # Throughput
            self.run_throughput_test()
            while self.running:
                time.sleep(0.1)
            self.running = True
            
            # Equivalent keys
            self.run_equivalent_key_test()
            
            self.log_status("\n✅ ALL TESTS COMPLETE!")
            
        except Exception as e:
            self.log_status(f"❌ Error: {e}\n")
        finally:
            self.running = False
    
    def clear_results(self):
        """Clear results text"""
        self.results_text.delete('1.0', 'end')
    
    # ==================== RESULTS/GRAPHS FUNCTIONS ====================
    
    def load_summary(self):
        """Load summary from CSV files"""
        try:
            summary = """
════════════════════════════════════════════════════════════
                    M-TEA PROJECT SUMMARY
════════════════════════════════════════════════════════════

📊 PROJECT OVERVIEW:
    This project compares the security and performance of:
    • TEA (Tiny Encryption Algorithm) - Original
    • M-TEA (Modified TEA) - Improved key schedule

════════════════════════════════════════════════════════════
🧪 AVAILABLE TESTS:

1️⃣  AVALANCHE EFFECT TEST
    └─ Measures: How 1-bit plaintext change affects ciphertext
    └─ Ideal: ~50% of output bits should change (32/64 bits)
    └─ Better cipher = closer to 50%

2️⃣  DIFFERENTIAL PROPAGATION TEST
    └─ Measures: How bit differences spread through rounds
    └─ Ideal: Rapid spread to many bits (>25 by round 5)
    └─ Better cipher = faster spread to all bits

3️⃣  THROUGHPUT TEST
    └─ Measures: Speed in encryptions/second
    └─ Unit: ops/sec
    └─ Trade-off: More rounds = more security, less speed

4️⃣  EQUIVALENT KEY TEST
    └─ Measures: How many keys produce same ciphertext
    └─ Ideal: ZERO equivalent keys
    └─ Goal: Full utilization of key space

════════════════════════════════════════════════════════════
📈 EXPECTED RESULTS (from baseline run):

    Metric                  TEA         M-TEA       Better?
    ────────────────────────────────────────────────────
    Avalanche (%)           ~48%        ~50%        M-TEA
    Differential Spread     Moderate    Rapid       M-TEA
    Throughput (ops/sec)    47,500      14,441      TEA
    Equivalent Keys         0           0           Equal

════════════════════════════════════════════════════════════
🎯 KEY FINDINGS:

    ✅ M-TEA provides better avalanche effect
    ✅ M-TEA has better differential propagation
    ⚠️  M-TEA is slower (due to more complex key schedule)
    ✅ Neither algorithm has equivalent keys

════════════════════════════════════════════════════════════
📝 HOW TO USE THIS UI:

    1. Go to "🔐 Encryption" tab
       └─ Enter plaintext and key
       └─ Click buttons to encrypt/decrypt

    2. Go to "📊 Tests" tab
       └─ Click "Run All Tests" or individual tests
       └─ View results in the Results panel

    3. Go to "📈 Results & Graphs" tab
       └─ View CSV data
       └─ Display graphs for analysis

════════════════════════════════════════════════════════════
            Created with ❤️ for cryptography research
════════════════════════════════════════════════════════════
            """
            self.summary_text.insert('end', summary)
        except Exception as e:
            self.summary_text.insert('end', f"Error loading summary: {e}")
    
    def view_avalanche_graph(self):
        """View avalanche graph"""
        try:
            import subprocess
            subprocess.Popen(['start', 'results/avalanche.png'], shell=True)
            messagebox.showinfo("Info", "Opening avalanche.png...")
        except:
            messagebox.showerror("Error", "Graph file not found. Run the test first!")
    
    def view_differential_graph(self):
        """View differential graph"""
        try:
            import subprocess
            subprocess.Popen(['start', 'results/differential.png'], shell=True)
            messagebox.showinfo("Info", "Opening differential.png...")
        except:
            messagebox.showerror("Error", "Graph file not found. Run the test first!")
    
    def view_throughput_graph(self):
        """View throughput graph"""
        try:
            import subprocess
            subprocess.Popen(['start', 'results/throughput.png'], shell=True)
            messagebox.showinfo("Info", "Opening throughput.png...")
        except:
            messagebox.showerror("Error", "Graph file not found. Run the test first!")


def main():
    """Main function"""
    root = tk.Tk()
    app = M_TEA_UI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
