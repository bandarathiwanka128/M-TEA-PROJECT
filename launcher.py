#!/usr/bin/env python
# ==============================
# M-TEA PROJECT - LAUNCHER
# ==============================
# Start the UI dashboard or CLI

import sys
import os

def show_menu():
    """Display menu"""
    print("""
╔════════════════════════════════════════════════════════════╗
║              M-TEA PROJECT - LAUNCHER                      ║
║                                                            ║
║  Choose how you want to run the project:                   ║
╚════════════════════════════════════════════════════════════╝

[1] 🖥️  Launch GUI Dashboard (Tkinter UI)
[2] 🖥️  Run Command-Line Tests (main.py)
[3] 📊 Open Results Folder
[4] ❌ Exit

""")

def launch_ui():
    """Launch Tkinter UI"""
    print("🚀 Launching GUI Dashboard...")
    try:
        from ui import main
        main()
    except ImportError:
        print("❌ Error: Tkinter is not available!")
        print("   Make sure Python was installed with tkinter support.")
    except Exception as e:
        print(f"❌ Error launching UI: {e}")

def launch_cli():
    """Launch CLI tests"""
    print("🚀 Running CLI Tests...")
    os.system("python main.py")

def open_results():
    """Open results folder"""
    print("📂 Opening results folder...")
    try:
        import subprocess
        if sys.platform == 'win32':
            subprocess.Popen(['explorer', 'results'])
        elif sys.platform == 'darwin':
            subprocess.Popen(['open', 'results'])
        else:
            subprocess.Popen(['xdg-open', 'results'])
    except Exception as e:
        print(f"Error opening results folder: {e}")

def main():
    """Main launcher"""
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            launch_ui()
            break
        elif choice == '2':
            launch_cli()
            break
        elif choice == '3':
            open_results()
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
