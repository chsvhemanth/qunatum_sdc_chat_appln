# Quick Start Guide

Get up and running with the Quantum Superdense Coding Chat in 5 minutes!

## 🚀 Installation

### 1. Open Command Prompt/PowerShell

```powershell
cd "C:\Users\HEMANTH\OneDrive\Desktop\qunatum sdc app"
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- `streamlit` - Web framework
- `qiskit` - Quantum computing framework
- `qiskit-aer` - Quantum simulator
- `matplotlib` - Circuit visualization
- `numpy` - Numerical computing

**Installation Time**: 3-5 minutes (first time only)

### 3. Verify Installation

```powershell
python setup.py
```

You should see:
```
✅ Python 3.x OK
✅ Streamlit installed
✅ Qiskit installed
✅ Qiskit Aer installed
✅ Matplotlib installed
✅ NumPy installed

✅ Setup verification complete!

📝 To start the application, run:
   streamlit run main.py
```

## 🎮 Running the Application

### Start the Server

```powershell
streamlit run main.py
```

Output should look like:

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  For better performance, install pyarrow: pip install --upgrade pyarrow
```

### Open in Browser

The app will automatically open in your default browser. If not:

**Click this link**: http://localhost:8501

## 💬 Using the Chat

### Setup (2-Minute Demo)

1. **Main Window - Select Alice**
   - Click "👩‍🔬 Play as Alice"
   - Go to "💬 Chat" tab

2. **Open New Browser Tab**
   - Go to http://localhost:8501
   - Click "👨‍🔬 Play as Bob"
   - Go to "💬 Chat" tab

3. **Send First Message (Alice)**
   - Type: "Hello Bob!"
   - Click "📤 Send"
   - You should see quantum encoding in progress

4. **See Response (Bob)**
   - Switch to Bob's browser tab
   - You should see Alice's message appear
   - Click "📊 Show quantum details" to see how it was encoded

5. **Send Reply (Bob)**
   - Type: "Hi Alice!"
   - Click "📤 Send"
   - Switch to Alice's tab to see the reply

### Explore Visualization

1. **Go to Visualization Tab**
   - Click "🔬 Visualization"
   - Choose a tab to explore:
     - **Protocol Overview**: How superdense coding works
     - **Circuit Visualization**: See quantum circuits
     - **Live Testing**: Test encoding/decoding
     - **Theory**: Mathematical details

2. **Try Test Circuit**
   - Select a 2-bit value: "00", "01", "10", or "11"
   - Click "🚀 Execute Quantum Circuit"
   - See the circuit and measurement result

## 📊 Understanding the Output

### When You Send a Message

**What Happens Behind the Scenes**:

```
You: "A"
  ↓
ASCII to Binary: 01000001
  ↓
Split into chunks: [01] [00] [00] [01]
  ↓
Each chunk through quantum circuit:
  - Prepare Bell state
  - Alice applies encoding gate
  - Bob decodes
  - Measure result
  ↓
Message appears in recipient's inbox
```

### Quantum Details Display

When you click "📊 Show quantum details", you see:

| Chunk | Original Bits | Encoding Gate | Measured Result |
|-------|---------------|---------------|-----------------|
| 1     | 01            | X             | 01              |
| 2     | 00            | I             | 00              |
| 3     | 00            | I             | 00              |
| 4     | 01            | X             | 01              |

**What it means**:
- **Original Bits**: The 2 bits you're transmitting
- **Encoding Gate**: Which quantum gate Alice applied (I, X, Z, or XZ)
- **Measured Result**: What Bob measured after decoding
- **✅ Success**: If original bits match measured result

## 🔬 Visualization Features

### Protocol Overview Tab

Learn how quantum superdense coding works:

```
Phase 1: Preparation
├─ Create 2-qubit system
├─ Prepare Bell state |Φ+⟩
└─ One qubit to Alice, one to Bob

Phase 2: Encoding
├─ Alice applies gate based on 2 bits
└─ 00→I, 01→X, 10→Z, 11→X+Z

Phase 3: Decoding
├─ Bob applies CNOT and Hadamard
└─ Bell state transforms to basis state

Phase 4: Measurement
├─ Both qubits measured
└─ Measurement = original 2 bits
```

### Circuit Visualization Tab

See actual quantum circuits with gates and measurements.

### Live Testing Tab

Test superdense coding with any 2-bit value:

1. Select bits: "00", "01", "10", or "11"
2. Click "Execute Quantum Circuit"
3. See which gate was applied
4. See measurement result

### Theory Tab

Deep dive into mathematics:
- Bell states and their properties
- Gate matrices
- Mathematical derivations

## 🎓 Learning Outcomes

By using this application, you'll understand:

✅ **Quantum Entanglement**: How Bell pairs work  
✅ **Quantum Gates**: Hadamard, CNOT, Pauli-X, Pauli-Z  
✅ **Quantum Measurement**: How measurement collapses superposition  
✅ **Superdense Coding**: Why 1 qubit → 2 classical bits  
✅ **Quantum Communication**: Practical application of quantum theory  
✅ **Quantum Simulation**: Using Qiskit to simulate quantum circuits  

## 💡 Tips & Tricks

### Send Longer Messages

Try messages of different lengths:
- Short: "Hi"
- Medium: "Hello Bob! How are you?"
- Long: "The quick brown fox jumps over the lazy dog"

The application automatically handles any ASCII text.

### Check Server Status

Look at the sidebar:
- **Alice's Inbox**: Number of messages from Bob
- **Bob's Inbox**: Number of messages from Alice

### Reset Everything

Click "🗑️ Clear All Messages" in the sidebar to clear message history.

### Change Roles

Click "🔄 Change Role" to switch between Alice and Bob (or go back to role selection).

## 🐛 Troubleshooting

### Issue: "Streamlit not found"

**Solution**:
```powershell
pip install streamlit
```

### Issue: Messages not appearing

**Solution**:
1. Make sure both tabs are using same server (http://localhost:8501)
2. Try refreshing the tab with F5
3. Make sure one is Alice and the other is Bob
4. Check sidebar for message counts

### Issue: "Port 8501 already in use"

**Solution** - Use a different port:
```powershell
streamlit run main.py --server.port 8502
```

Then open: http://localhost:8502

### Issue: Quantum errors

**Solution**:
1. Try simpler messages (e.g., "A" instead of special characters)
2. Check Python version: `python --version` (need 3.8+)
3. Check Qiskit: `python -c "from qiskit import QuantumCircuit; print('OK')"`

## 📚 File Structure

```
quantum sdc app/
├── main.py                 ← Start here
├── ui_components.py        ← Chat interface
├── quantum_protocol.py     ← Quantum circuits
├── message_handler.py      ← Message storage
├── binary_utils.py         ← Text conversion
├── visualization.py        ← Educational visualizations
├── requirements.txt        ← Dependencies
├── setup.py               ← Installation checker
├── README.md              ← Full documentation
├── TECHNICAL_DOCS.md      ← Deep technical details
└── QUICKSTART.md          ← This file
```

## 🚀 Next Steps

1. **Send your first message** ✓ (from above)
2. **Explore visualizations** - Click the Visualization tab
3. **Read the theory** - Understand the math behind quantum gates
4. **Try different messages** - See how longer texts are encoded
5. **Review the code** - Understand the implementation
6. **Modify and extend** - Add new features!

## 📖 Further Learning

### Quantum Concepts

- **Superposition**: A quantum bit can be 0, 1, or both simultaneously
- **Entanglement**: Two qubits can be correlated in ways impossible classically
- **Bell States**: Maximally entangled two-qubit states
- **Measurement**: Reading quantum state (collapses superposition)

### Resources

- [Qiskit Learning](https://learning.quantum.ibm.com/) - Free quantum computing course
- [Superdense Coding Wikipedia](https://en.wikipedia.org/wiki/Superdense_coding)
- [Bell State Wikipedia](https://en.wikipedia.org/wiki/Bell_state)

## ❓ FAQ

**Q: Why do I need two browser tabs?**  
A: Each tab is a separate Streamlit session. The server is shared, so both sessions access the same message queues. This simulates two different users.

**Q: Are messages saved?**  
A: No! Messages exist only in server memory. Refresh the page and they're gone. This is by design - realistic simulation of quantum channels.

**Q: Can I run on multiple computers?**  
A: Yes! To access from another computer:
```
1. Find your IP: ipconfig (Windows)
2. Share: http://YOUR_IP:8501
3. Both computers connect to same server
```

**Q: Why does each message take time to send?**  
A: Each 2-bit chunk must run through a full quantum circuit simulation. Multiple chunks = multiple simulations. This is realistic!

**Q: Can I modify the protocol?**  
A: Yes! Edit `quantum_protocol.py` to experiment with different circuits, gates, or backends.

**Q: How do I add more users?**  
A: Currently supports Alice & Bob. To add more users, modify `message_handler.py` to support N users instead of 2.

---

**Ready to start?** Run this command now:

```powershell
streamlit run main.py
```

Then open http://localhost:8501 in your browser! 🚀

