# M-TEA PROJECT - UI DASHBOARD ✨

## 🎯 What's New?

Your M-TEA project now includes a **professional GUI dashboard** for easy experimentation!

---

## 🚀 Quick Start

### Three Ways to Run:

```bash
# BEST: GUI Dashboard (Interactive)
python ui.py

# ALTERNATIVE: Command-line (Automatic tests)
python main.py

# MENU: Choose between UI and CLI
python launcher.py
```

---

## 🖥️ GUI Dashboard Features

### Tab 1: 🔐 Encryption
```
Input Boxes:
├─ Plaintext (hex):  0x11111111, 0x22222222
└─ Key (4x hex):     0xa56babcd, 0xffff, 0x12345678, 0x87654321

Action Buttons:
├─ 🔐 Encrypt with TEA
├─ 🔐 Encrypt with M-TEA
├─ 🔓 Decrypt (TEA)
└─ 🔓 Decrypt (M-TEA)

Output Box:
└─ Shows results instantly
```

### Tab 2: 📊 Tests
```
Test Buttons:
├─ 📈 Run Avalanche Test
├─ 📊 Run Differential Test
├─ ⏱️ Run Throughput Test
├─ 🔑 Run Equivalent Key Test
└─ 🚀 Run All Tests

Status Panel:
└─ Real-time progress updates

Results Panel:
└─ Test results with statistics
```

### Tab 3: 📈 Results & Graphs
```
Graph Buttons:
├─ 📊 View Avalanche Graph
├─ 📈 View Differential Graph
└─ ⏱️ View Throughput Graph

Summary:
└─ Project overview and findings
```

---

## 🎨 UI Design

```
╔══════════════════════════════════════════════════════════════╗
║                  M-TEA Dashboard                             ║
║  [🔐 Encryption] [📊 Tests] [📈 Results & Graphs]            ║
╠══════════════════════════════════════════════════════════════╣
║                                                               ║
║  ┌────────────────────┐  ┌──────────────────────────────┐    ║
║  │ 📝 Input Section   │  │ 🔘 Action Buttons            │    ║
║  │                    │  │                              │    ║
║  │ Plaintext:         │  │ [🔐 Encrypt TEA]             │    ║
║  │ [0x11111111......]│  │ [🔐 Encrypt M-TEA]           │    ║
║  │                    │  │ [🔓 Decrypt TEA]             │    ║
║  │ Key:               │  │ [🔓 Decrypt M-TEA]           │    ║
║  │ [0xa56babcd...]   │  │                              │    ║
║  │                    │  │ Output:                      │    ║
║  │                    │  │ ┌──────────────────────────┐ │    ║
║  │                    │  │ │ ✅ Ciphertext:           │ │    ║
║  │                    │  │ │ 0xb2f282da, 0xe01b...   │ │    ║
║  │                    │  │ └──────────────────────────┘ │    ║
║  └────────────────────┘  └──────────────────────────────┘    ║
║                                                               ║
╚══════════════════════════════════════════════════════════════╝
```

---

## ✨ Key Features

### 🎯 Easy Input
- Copy-paste hex values
- Auto-parse format
- Example values provided

### 🔄 Real-time Results
- Instant encryption/decryption
- Live test updates
- Progress indicators

### 📊 Integrated Graphs
- One-click graph viewing
- Matplotlib visualization
- PNG export ready

### 🧪 All Tests Included
- Avalanche Effect
- Differential Propagation
- Throughput Analysis
- Equivalent Key Detection

### 🛠️ Professional UI
- Multi-tab layout
- Scroll boxes for long output
- Error handling
- Status messages

---

## 💻 Technical Details

### Built With:
- **UI Framework**: Tkinter (built-in with Python)
- **Graphs**: Matplotlib
- **Backend**: Your TEA/M-TEA implementation
- **Threading**: Async test execution (no freezing!)

### File Structure:
```
M-TEA-PROJECT/
├── ui.py          ← Main GUI dashboard
├── launcher.py    ← Interactive launcher menu
├── main.py        ← CLI version (still available!)
└── [existing files]
```

---

## 🎓 Usage Examples

### Example 1: Encrypt Data
```
1. Open ui.py
2. Go to "🔐 Encryption" tab
3. Enter plaintext: 0x11111111, 0x22222222
4. Enter key: 0xa56babcd, 0xffff, 0x12345678, 0x87654321
5. Click "🔐 Encrypt with M-TEA"
6. See ciphertext instantly!
```

### Example 2: Run Security Tests
```
1. Open ui.py
2. Go to "📊 Tests" tab
3. Click "🚀 Run All Tests"
4. Watch progress in status panel
5. View results as they complete
6. Graphs auto-generate
```

### Example 3: Compare Results
```
1. Go to "📈 Results & Graphs" tab
2. Click buttons to view graphs:
   - Avalanche distribution
   - Differential propagation
   - Throughput comparison
```

---

## 🚀 Performance Features

### Threaded Tests
- ✅ UI stays responsive
- ✅ Status updates live
- ✅ No freezing during long tests

### Efficient Parsing
- ✅ Multiple input formats supported
- ✅ Error handling with messages
- ✅ Auto-detection of formats

### Progress Feedback
- ✅ Status messages during tests
- ✅ Results logged in real-time
- ✅ Visual indicators

---

## 🔧 System Requirements

### Required:
- Python 3.7+
- Tkinter (usually built-in)
- Matplotlib (`pip install matplotlib`)

### Optional:
- Git (for version control)
- GitHub account (for pushing)

### Check Installation:
```bash
# Verify Python version
python --version

# Check Tkinter
python -c "import tkinter; print('OK')"

# Check Matplotlib
pip list | grep matplotlib
```

---

## 📚 File Reference

| File | Purpose |
|------|---------|
| `ui.py` | 🖥️ Main GUI dashboard |
| `launcher.py` | 🚀 Interactive menu launcher |
| `main.py` | 🖥️ CLI version (original) |
| `tea.py` | 🔐 TEA implementation |
| `mtea.py` | 🔐 M-TEA implementation |
| `*_test.py` | 🧪 Test modules |
| `graphs.py` | 📊 Visualization |

---

## 🎉 Summary

You now have:

✅ **GUI Dashboard** for easy experimentation  
✅ **CLI Mode** for batch testing  
✅ **Launcher Menu** for choosing interface  
✅ **Real-time Results** with graphs  
✅ **Professional UI** with all features  

Choose your preferred way to use the project!

---

**Ready to experiment? Run:**
```bash
python ui.py
```

**Enjoy! 🚀**
