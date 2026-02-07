# 🌐 Quantum Superdense Coding Chat Application

A complete end-to-end implementation of a two-user quantum communication chat application using the **Quantum Superdense Coding Protocol**. This educational project demonstrates quantum mechanics principles in action through an interactive web interface.

---

## 📋 Overview

This application simulates quantum communication between two users (**Alice** and **Bob**) using the Quantum Superdense Coding Protocol. Messages are encoded into quantum states, transmitted through a simulated quantum channel, and decoded back into readable text.

### ✨ Key Features

- **Two-User Real-Time Chat**: Alice and Bob communicate simultaneously
- **Quantum Superdense Coding Protocol**: Messages encoded using quantum gates and Bell states
- **Streamlit Web Interface**: Modern, interactive UI
- **Qiskit Quantum Simulation**: Realistic quantum circuit execution
- **Server-Only Memory**: No data persistence (messages exist only in RAM)
- **Interactive Visualization**: View quantum circuits and the encoding/decoding process
- **Educational Focus**: Clear explanations of quantum mechanics concepts
- **Arbitrary-Length Messages**: Support for any text message up to system limits

---

## 🤔 How It Works

### The Quantum Superdense Coding Protocol Explained

Quantum Superdense Coding is a quantum communication protocol where **2 classical bits** can be transmitted by sending only **1 qubit** from Alice to Bob. Here's the step-by-step process:

#### **Step 1: Entanglement Setup**
1. Alice and Bob share an **entangled pair (Bell state)** - specifically the $|\Phi^+\rangle$ state
2. This state is: $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$
3. Alice holds qubit 1, Bob holds qubit 2

#### **Step 2: Message Encoding**
Messages are encoded in 2-bit chunks:
- **00** → Apply **Identity (I)** gate to Alice's qubit
- **01** → Apply **Pauli-X (NOT)** gate to Alice's qubit
- **10** → Apply **Pauli-Z** gate to Alice's qubit
- **11** → Apply **X then Z** gates to Alice's qubit

#### **Step 3: Bell Measurement**
After Alice applies her gate:
1. Alice and Bob perform a **Bell measurement** on their qubits
2. This is a joint measurement of both qubits
3. The measurement result is **4 classical outcomes** (00, 01, 10, 11), each corresponding to a specific Bell state

#### **Step 4: Decoding**
The measurement result maps to the original 2-bit message:
- Measurement → 00 maps to sent bits → 00
- Measurement → 01 maps to sent bits → 01
- Measurement → 10 maps to sent bits → 10
- Measurement → 11 maps to sent bits → 11

### Message Flow in the Application

```
┌─────────────────────────────────────────────────────────────┐
│                    MESSAGE TRANSMISSION                      │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  1. USER INPUT                                               │
│     Alice types message: "Hello"                              │
│                         ↓                                      │
│  2. TEXT TO BINARY CONVERSION                                │
│     "H" → 01001000 (8-bit ASCII)                             │
│     "e" → 01100101                                           │
│     ... (each character → 8 bits)                            │
│                         ↓                                      │
│  3. 2-BIT CHUNKING                                           │
│     01001000 → [01][00][10][00]                             │
│                         ↓                                      │
│  4. QUANTUM ENCODING                                         │
│     For each 2-bit chunk:                                    │
│     ├─ Prepare Bell state |Φ+⟩                             │
│     ├─ Apply gate (I, X, Z, or XZ based on bits)            │
│     ├─ Perform Bell measurement                             │
│     └─ Get classical result (00, 01, 10, or 11)             │
│                         ↓                                      │
│  5. MESSAGE TRANSMISSION                                     │
│     Results stored in server's in-memory queue               │
│     (Alice's outgoing → Bob's incoming)                      │
│                         ↓                                      │
│  6. RECIPIENT RECEIVES                                       │
│     Bob retrieves quantum results from his queue              │
│                         ↓                                      │
│  7. QUANTUM DECODING                                         │
│     Bell measurement result → original 2-bit chunk           │
│     [01][00][10][00] ← decoded from quantum measurements    │
│                         ↓                                      │
│  8. BINARY TO TEXT CONVERSION                                │
│     01001000 → "H"                                           │
│     01100101 → "e"                                           │
│     ... (reconstruct original message)                       │
│                         ↓                                      │
│  9. DISPLAY MESSAGE                                          │
│     "Hello" displayed in Bob's chat                          │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### Technical Implementation Details

#### **Binary Encoding**
- Each character is converted to **8-bit ASCII** representation
- Example: 'A' (ASCII 65) → 01000001

#### **2-Bit Chunking**
- 8-bit binary string split into four 2-bit chunks
- Example: 01000001 → [01][00][00][01]
- Each chunk is processed through a separate quantum circuit

#### **Quantum Circuit for Each 2-Bit Chunk**
```
Input: 2-bit value (00, 01, 10, or 11)
       ↓
  1. Prepare Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
       ├─ Qubit 1: Hadamard
       ├─ Both qubits: CNOT
       ↓
  2. Apply encoding gate based on 2-bit value
       ├─ 00 → Identity (no operation)
       ├─ 01 → Pauli-X (bit flip)
       ├─ 10 → Pauli-Z (phase flip)
       └─ 11 → Pauli-X then Pauli-Z
       ↓
  3. Perform Bell measurement
       ├─ Apply Hadamard to qubit 1
       ├─ Apply CNOT with qubit 1 as control
       ├─ Measure both qubits
       ↓
Output: 2-bit measurement result (00, 01, 10, or 11)
```

#### **Message Server (In-Memory Storage)**
- Two separate queues: one for Alice's messages, one for Bob's
- Uses Python `queue.Queue` (thread-safe)
- Messages stored as dataclass objects with metadata:
  - `sender`: Alice or Bob
  - `recipient`: Recipient's role
  - `text`: Original message
  - `timestamp`: When message was sent
- No persistence to disk (all data lost on application restart)

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+** (3.10 recommended)
- **pip** (Python package manager)

### Installation

1. **Navigate to the project directory**
```bash
cd "quantum sdc app"
```

2. **Install dependencies**
```bash
pip install streamlit>=1.28.0 qiskit>=0.40.0 qiskit-aer>=0.12.0 matplotlib>=3.7.0 numpy>=1.24.0
```

Or using the requirements file:
```bash
pip install -r requirements.txt
```

### Running the Application

```bash
streamlit run main.py
```

The application will automatically open in your default browser at `http://localhost:8501`

If it doesn't open automatically, visit: **http://localhost:8501**

---

## 📖 Using the Chat Application

### Step 1: Role Selection
- When you first open the app, select your role: **Alice** or **Bob**
- You can switch roles anytime using the sidebar

### Step 2: Chat Interface
- **Message Composition**: Type your message in the text input box
- **Send Message**: Click the "Send" button or press Enter
- **Message Display**: 
  - Your messages appear on the right (blue)
  - Recipient's messages appear on the left (gray)
  - Shows sender, timestamp, and message content

### Step 3: Message History
- All messages in the current session are displayed in the chat window
- Scroll up to see older messages
- Messages are cleared when you refresh or restart the application

### Step 4: Visualization Tab
- Click on the **"🔬 Visualization"** tab to explore:
  - **Quantum Circuit Diagrams**: See the exact quantum gates used
  - **Process Breakdown**: Step-by-step visualization of encoding/decoding
  - **Live Testing**: Input test messages and see the quantum process
  - **Educational Content**: Learn about quantum mechanics concepts

### Step 5: Settings (Sidebar)
- Adjust display preferences
- View application information
- See technical details about the protocol

---

## 📁 Project Structure

```
quantum_sdc_app/
├── main.py                    # Streamlit app entry point
├── ui_components.py           # UI components (chat, role selection, visualization)
├── quantum_protocol.py        # Quantum Superdense Coding protocol implementation
├── message_handler.py         # In-memory message server and routing
├── binary_utils.py            # Binary encoding/decoding utilities
├── visualization.py           # Quantum circuit visualization
├── requirements.txt           # Python dependencies
├── setup.py                   # Package setup (optional)
├── README.md                  # This file
├── PROJECT_SUMMARY.md         # Detailed project documentation
└── TECHNICAL_DOCS.md          # Advanced technical documentation
```

### Key Modules Explained

| Module | Purpose |
|--------|---------|
| `main.py` | Application entry point, orchestrates the Streamlit interface |
| `ui_components.py` | All UI elements: role selection, chat interface, visualization |
| `quantum_protocol.py` | Core quantum protocol implementation with Qiskit |
| `message_handler.py` | In-memory message queues and routing system |
| `binary_utils.py` | Conversion between text ↔ binary ↔ 2-bit chunks |
| `visualization.py` | Quantum circuit rendering and process visualization |

---

## 🔧 Configuration & Customization

### Application Settings
The sidebar allows you to configure:
- **Display theme** and layout preferences
- **Message refresh rate** for real-time updates
- **Quantum circuit display** options

### Modifying Quantum Parameters
To change quantum circuit behavior, edit `quantum_protocol.py`:
```python
# Bell state preparation
# Default: |Φ+⟩ state
# Can be changed to other Bell states: |Φ-⟩, |Ψ+⟩, |Ψ-⟩
```

### Extending the Protocol
To support longer messages or different encoding:
1. Modify `binary_utils.py` for different bit-chunking strategies
2. Update gate mappings in `quantum_protocol.py`
3. Adjust Bell measurement interpretation in `message_handler.py`

---

## 🧪 Testing & Validation

### Test Scenarios

1. **Single Character Message**
   - Send "A" from Alice to Bob
   - Verify correct reception in Bob's chat

2. **Multi-Character Message**
   - Send "Hello World" from Alice to Bob
   - Check message integrity

3. **Bidirectional Communication**
   - Alice sends message
   - Bob replies
   - Verify both messages appear correctly

4. **Visualization**
   - Open both Chat and Visualization tabs
   - Send a message and watch the quantum process

### Expected Behavior
- Messages should arrive intact and in order
- No message loss or corruption
- Quantum circuits should execute successfully
- Both users should see correct message history

---

## 📊 Performance & Limitations

| Aspect | Details |
|--------|---------|
| **Max Message Length** | Limited by available system memory |
| **User Count** | Fixed at 2 (Alice and Bob) |
| **Persistence** | None (messages lost on app restart) |
| **Latency** | <100ms for typical messages (depends on CPU) |
| **Scalability** | Single-machine deployment only |
| **Quantum Backend** | Qiskit Aer simulator (no real quantum hardware) |

---

## 🎓 Educational Value

This project demonstrates:
- ✅ **Quantum Entanglement**: Bell state preparation and use
- ✅ **Quantum Gates**: Pauli-X, Pauli-Z, Hadamard, CNOT operations
- ✅ **Quantum Measurement**: Bell basis measurement and collapse
- ✅ **Quantum Information**: Encoding classical bits in quantum states
- ✅ **Protocol Implementation**: Real-world quantum communication simulation
- ✅ **Software Engineering**: Modular design, clean architecture, documentation

---

## 🐛 Troubleshooting

### Issue: App won't start
**Solution**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Port 8501 already in use
**Solution**: Use a different port
```bash
streamlit run main.py --server.port 8502
```

### Issue: Quantum circuits not displaying
**Solution**: Ensure matplotlib is installed
```bash
pip install --upgrade matplotlib
```

### Issue: Messages not appearing in recipient's chat
**Solution**: 
- Ensure you've selected different roles in different browser windows/tabs
- Refresh the page to sync session state
- Check browser console for error messages

### Issue: Slow message processing
**Solution**: This is normal for complex messages. Quantum circuit simulation is CPU-intensive.

---

## 📚 Additional Resources

### Understanding Quantum Superdense Coding
- [IBM Quantum Learning](https://qiskit.org/learn)
- [Quantum Computing Basics](https://en.wikipedia.org/wiki/Superdense_coding)

### Qiskit Documentation
- [Qiskit Official Docs](https://qiskit.org/documentation)
- [Qiskit Tutorials](https://github.com/Qiskit/qiskit-tutorials)

### Streamlit Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [Streamlit Community](https://discuss.streamlit.io)

---

## 📝 License & Attribution

This project is an educational implementation of the Quantum Superdense Coding protocol using modern quantum computing frameworks.

**Built with:**
- [Streamlit](https://streamlit.io/) - Web framework
- [Qiskit](https://qiskit.org/) - Quantum computing
- [Matplotlib](https://matplotlib.org/) - Visualization
- [NumPy](https://numpy.org/) - Numerical computing

---

## 🤝 Contributing

This is an educational project. Improvements and contributions are welcome:

1. **Report Issues**: Found a bug? Create an issue with details
2. **Propose Features**: Ideas for enhancement? Open a discussion
3. **Improve Docs**: Better explanations? Submit a pull request
4. **Extend Protocol**: Want to support other quantum protocols? Contribute!

---

## ❓ FAQ

**Q: Why is it called "Superdense Coding"?**  
A: Because you can send 2 bits of classical information by transmitting only 1 qubit, effectively doubling the "density" of information transmission.

**Q: How is this different from classical communication?**  
A: Superdense Coding relies on quantum entanglement. Without quantum mechanics, you couldn't achieve this information density.

**Q: Can I run this on a real quantum computer?**  
A: Yes! By changing the backend in `quantum_protocol.py` from `AerSimulator` to IBM's `IBMBackend`, but it requires an IBM Quantum account.

**Q: What if I want to add more users?**  
A: The protocol works for 2 users. Supporting more would require a different quantum protocol design.

**Q: Are the messages actually transmitted through quantum channels?**  
A: No, this is a simulation. The quantum encoding/decoding happens on a classical computer using a quantum simulator. Real quantum channels would require quantum networking infrastructure.

---

## 📞 Support

For questions or issues:
1. Check the **TECHNICAL_DOCS.md** for detailed implementation details
2. Review **PROJECT_SUMMARY.md** for project completion status
3. Check the code comments for inline documentation
4. Visit the Streamlit community forums

---

**Happy quantum communicating! 🚀**

Last Updated: February 2026
