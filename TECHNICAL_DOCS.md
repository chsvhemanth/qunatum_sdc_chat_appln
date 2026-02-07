# Quantum Superdense Coding Chat - Technical Documentation

## 📚 Table of Contents

1. [Protocol Overview](#protocol-overview)
2. [Message Encoding Pipeline](#message-encoding-pipeline)
3. [Code Structure](#code-structure)
4. [Quantum Circuit Details](#quantum-circuit-details)
5. [API Reference](#api-reference)
6. [Examples](#examples)
7. [Debugging Guide](#debugging-guide)

---

## Protocol Overview

### What is Quantum Superdense Coding?

Quantum Superdense Coding is a quantum communication protocol that enables Alice to transmit 2 classical bits to Bob using only 1 qubit, with the help of a pre-shared entangled pair (Bell state).

### Why It's Important

- **Quantum Advantage**: Achieves better classical capacity than classical communication
- **Entanglement Demonstration**: Shows practical application of quantum entanglement
- **Foundation for Quantum Communication**: Base for more advanced quantum protocols

### Protocol Steps

```
Phase 1: Preparation (performed by server)
  ├─ Create 2-qubit system (Alice's qubit + Bob's qubit)
  ├─ Prepare Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
  └─ Distribute one qubit to Alice, one to Bob

Phase 2: Encoding (Alice)
  ├─ Read 2 classical bits to encode
  ├─ Apply appropriate gate to her qubit:
  │  ├─ Bits 00 → Apply Identity (I)
  │  ├─ Bits 01 → Apply Pauli-X
  │  ├─ Bits 10 → Apply Pauli-Z
  │  └─ Bits 11 → Apply Pauli-X followed by Pauli-Z
  └─ Send qubit to Bob

Phase 3: Decoding (Bob)
  ├─ Receive qubit from Alice
  ├─ Apply decoding operations:
  │  ├─ Apply CNOT gate (control=Alice's qubit, target=Bob's qubit)
  │  └─ Apply Hadamard gate to Alice's qubit
  └─ Bell state transforms to one of: |00⟩, |01⟩, |10⟩, |11⟩

Phase 4: Measurement
  ├─ Measure both qubits in computational basis
  ├─ Measurement outcome = original 2 bits
  └─ Return classical bits to application layer
```

### Bell States and Encoding

The key insight: encoding gates transform the Bell state to different orthogonal states

```
Original state: |Φ+⟩ = (|00⟩ + |11⟩)/√2

After Alice's encoding:
  I  : |Φ+⟩ = (|00⟩ + |11⟩)/√2  ← Decoded to |00⟩ after Bob's ops
  X  : |Ψ+⟩ = (|01⟩ + |10⟩)/√2  ← Decoded to |01⟩ after Bob's ops
  Z  : |Φ-⟩ = (|00⟩ - |11⟩)/√2  ← Decoded to |10⟩ after Bob's ops
  XZ : |Ψ-⟩ = (|01⟩ - |10⟩)/√2  ← Decoded to |11⟩ after Bob's ops
```

After Bob applies CNOT and Hadamard, each Bell state maps to unique basis state.

---

## Message Encoding Pipeline

### Step-by-Step Example: Encoding "Hi"

#### Step 1: ASCII to Binary (8-bit per character)

```
Input: "Hi"

Character 'H':
  ASCII value: 72
  Binary (8-bit): 01001000

Character 'i':
  ASCII value: 105
  Binary (8-bit): 01101001

Complete binary: 01001000 01101001
```

#### Step 2: Split into 2-bit Chunks

```
Binary: 01001000 01101001
          ││ ││ ││ ││ ││ ││ ││ ││

Chunks: [01] [00] [10] [00] [01] [10] [01]
         ^     ^     ^     ^     ^     ^     ^
         1     2     3     4     5     6     7
```

#### Step 3: Quantum Encode Each Chunk

For each 2-bit chunk, execute quantum circuit:

```
Chunk 1: 01
├─ Bell State Prep: |Φ+⟩
├─ Alice Encoding: Apply X gate
├─ Bob Decoding: Apply CNOT, then Hadamard
├─ Measurement: Result = |01⟩ = "01" ✓
└─ Encoded: 01

Chunk 2: 00
├─ Bell State Prep: |Φ+⟩
├─ Alice Encoding: Apply Identity (no-op)
├─ Bob Decoding: Apply CNOT, then Hadamard
├─ Measurement: Result = |00⟩ = "00" ✓
└─ Encoded: 00

[Continue for remaining chunks...]
```

#### Step 4: Reconstruct Binary

```
Chunk results: [01] [00] [10] [00] [01] [10] [01]
                 ││   ││   ││   ││   ││   ││   ││

Reconstructed binary: 01001000 01101001
```

#### Step 5: Binary to Text

```
First 8 bits:  01001000 → Character 72 → 'H'
Next 8 bits:   01101001 → Character 105 → 'i'

Output: "Hi" ✓
```

### Error Handling

In a real quantum system, decoherence could cause measurement errors. The application handles this by:

1. **Single-shot execution**: Each chunk measured once (realistic simulation)
2. **Error detection**: Compares input vs. output bits
3. **Warning display**: Shows if bits don't match

---

## Code Structure

### Module Breakdown

#### `main.py`
Entry point for the Streamlit application.

**Responsibilities**:
- Configure Streamlit settings
- Initialize global state
- Coordinate main UI tabs

**Key Functions**:
```python
def main():
    # Application orchestrator
    # Initializes servers and displays UI
```

#### `ui_components.py`
All user interface components and layout.

**Responsibilities**:
- Role selection interface
- Chat display and composition
- Message management UI
- Visualization controls

**Key Functions**:
```python
def initialize_session_state():
    # Set up Streamlit session state

def role_selection_page():
    # Display role selection (Alice/Bob)

def display_chat_interface(role):
    # Main chat interface for a role

def display_visualization_page():
    # Quantum mechanics learning interface
```

#### `quantum_protocol.py`
Core quantum superdense coding implementation.

**Responsibilities**:
- Quantum circuit creation
- Bell state preparation
- Gate operations
- Measurement simulation

**Key Classes**:
```python
class SuperdenseCodingProtocol:
    def create_bell_state(qc, q0, q1):
        # Prepare Bell state |Φ+⟩
    
    def apply_encoding_gate(qc, qubit, gate):
        # Apply Alice's encoding gate
    
    def apply_decoding_gates(qc, q0, q1):
        # Apply Bob's decoding operations
    
    def encode_and_decode_bits(bits):
        # Complete quantum protocol for 2 bits
```

#### `message_handler.py`
Server-side message management (in-memory only).

**Responsibilities**:
- Message queue management
- User-specific message filtering
- Thread-safe operations

**Key Classes**:
```python
class MessageServer:
    def send_message(sender, text, bits_data):
        # Route message to recipient's queue
    
    def get_messages_for(recipient):
        # Retrieve all messages for a user
    
    def get_latest_message(recipient):
        # Get most recent message
```

**Global Instance**:
```python
def get_message_server():
    # Returns global singleton MessageServer instance
```

#### `binary_utils.py`
Text and binary conversion utilities.

**Key Functions**:
```python
def text_to_binary(text):
    # Convert text to 8-bit ASCII binary

def binary_to_text(binary):
    # Convert 8-bit ASCII binary back to text

def binary_to_2bit_chunks(binary):
    # Split binary into 2-bit chunks

def chunks_to_binary(chunks):
    # Reconstruct binary from chunks

def get_encoding_gate(bits):
    # Map 2-bit string to gate operation
```

#### `visualization.py`
Quantum circuit visualization and step-by-step process display.

**Key Functions**:
```python
def display_quantum_circuit_visualization():
    # Show quantum circuit diagram

def display_encoding_decoding_process(message_text):
    # Step-by-step process breakdown

def create_circuit_for_message(message_text):
    # Generate circuits for each message chunk

def display_circuit_explanation():
    # Educational material about quantum mechanics
```

### Data Flow

```
User Input (Text)
    ↓
[ui_components.py] display_chat_interface()
    ↓
[binary_utils.py] text_to_binary()
    ↓
[binary_utils.py] binary_to_2bit_chunks()
    ↓
For each chunk:
    ├─→ [quantum_protocol.py] encode_and_decode_bits()
    │       ├─→ create_bell_state()
    │       ├─→ apply_encoding_gate()
    │       ├─→ apply_decoding_gates()
    │       └─→ Measure qubits
    └─→ Store (chunk, gate, result)
    ↓
[message_handler.py] send_message()
    ├─→ Create Message object
    └─→ Route to recipient's queue
    ↓
[ui_components.py] Display to recipient
    ├─→ Show message text
    └─→ Option: Show quantum details
    ↓
Recipient reads message
```

---

## Quantum Circuit Details

### Bell State Preparation

**Goal**: Create maximally entangled state |Φ+⟩ = (|00⟩ + |11⟩)/√2

**Qiskit Code**:
```python
def create_bell_state(qc, q0, q1):
    qc.h(q0)        # Hadamard on qubit 0
    qc.cx(q0, q1)   # CNOT: q0 is control, q1 is target
    return qc
```

**Circuit Diagram**:
```
q0: ──H──■──
        ┌─┴─┐
q1: ────┤ X ├
        └───┘
```

**Mathematical Details**:
```
Initial state: |00⟩

After H(q0): (|0⟩ + |1⟩)/√2 ⊗ |0⟩ = (|00⟩ + |10⟩)/√2

After CNOT:
  When q0 = |0⟩: q1 unchanged → |00⟩
  When q0 = |1⟩: q1 flipped → |11⟩
  
Result: (|00⟩ + |11⟩)/√2 = |Φ+⟩ ✓
```

### Encoding Gates

#### Identity (00)
```python
# No operation
qc.i(qubit)  # or simply do nothing
```

No change to state: |Φ+⟩ → |Φ+⟩

#### Pauli-X Gate (01)
```python
qc.x(qubit)
```

Flips basis: |Φ+⟩ → |Ψ+⟩

**Matrix**:
```
X = [ 0  1 ]
    [ 1  0 ]
```

#### Pauli-Z Gate (10)
```python
qc.z(qubit)
```

Introduces phase: |Φ+⟩ → |Φ-⟩

**Matrix**:
```
Z = [ 1   0 ]
    [ 0  -1 ]
```

#### XZ Gate (11)
```python
qc.x(qubit)
qc.z(qubit)
# Or equivalently:
qc.y(qubit)  # (up to phase factor)
```

Combined transformation: |Φ+⟩ → |Ψ-⟩

### Decoding Operations

**Qiskit Code**:
```python
def apply_decoding_gates(qc, q0, q1):
    qc.cx(q0, q1)   # CNOT
    qc.h(q0)        # Hadamard
    return qc
```

**Effect on Bell States**:
```
|Φ+⟩ → CNOT → H → |00⟩
|Ψ+⟩ → CNOT → H → |01⟩
|Φ-⟩ → CNOT → H → |10⟩
|Ψ-⟩ → CNOT → H → |11⟩
```

This is the inverse of Bell state preparation!

### Complete Circuit

**For encoding bits "01"**:
```
q0: ──H──■──X──■──H──┤ M ├──
       ┌─┴─┐└─┬─┘───┤ ├───
q1: ───┤ X ├──■──────┤ M ├──
       └───┘        └─────┘
c0: ═════════════════════════ 0
c1: ═════════════════════════ 1

Execution flow:
1. H(q0): Create superposition
2. CNOT: Entangle → Bell state |Φ+⟩
3. X(q0): Apply Alice's encoding gate
4. CNOT: Begin decoding
5. H(q0): Complete decoding
6. Measure both qubits: Get "01"
```

---

## API Reference

### `binary_utils.py`

#### `text_to_binary(text: str) -> str`

Converts text to 8-bit ASCII binary.

**Parameters**:
- `text`: Input string

**Returns**:
- Binary string (e.g., "01001000" for "H")

**Example**:
```python
>>> text_to_binary("A")
'01000001'
>>> text_to_binary("AB")
'0100000101000010'
```

#### `binary_to_text(binary: str) -> str`

Converts 8-bit ASCII binary back to text.

**Parameters**:
- `binary`: Binary string with 8-bit characters

**Returns**:
- Decoded text string

**Example**:
```python
>>> binary_to_text('01001000')
'H'
>>> binary_to_text('0100100001101001')
'Hi'
```

#### `binary_to_2bit_chunks(binary: str) -> List[str]`

Splits binary into 2-bit chunks.

**Parameters**:
- `binary`: Binary string

**Returns**:
- List of 2-bit strings

**Example**:
```python
>>> binary_to_2bit_chunks('01001000')
['01', '00', '10', '00']
```

### `quantum_protocol.py`

#### `SuperdenseCodingProtocol.encode_and_decode_bits(bits: str) -> str`

Execute complete quantum superdense coding for one 2-bit chunk.

**Parameters**:
- `bits`: 2-bit string ("00", "01", "10", or "11")

**Returns**:
- Measurement result (2-bit string)

**Example**:
```python
protocol = get_protocol()
result = protocol.encode_and_decode_bits("01")
print(result)  # Output: "01"
```

#### `get_protocol() -> SuperdenseCodingProtocol`

Get global protocol singleton instance.

**Returns**:
- Singleton SuperdenseCodingProtocol instance

**Example**:
```python
protocol = get_protocol()
# Use protocol instance for encoding
```

### `message_handler.py`

#### `MessageServer.send_message(sender: str, text: str, bits_data: List = None) -> Message`

Send a message from Alice or Bob.

**Parameters**:
- `sender`: "Alice" or "Bob"
- `text`: Message text
- `bits_data`: Optional list of (bits, gate, result) tuples

**Returns**:
- Message object created

**Example**:
```python
server = get_message_server()
msg = server.send_message("Alice", "Hello Bob!", bits_data=[...])
```

#### `MessageServer.get_messages_for(recipient: str) -> List[Message]`

Get all messages for a recipient.

**Parameters**:
- `recipient`: "Alice" or "Bob"

**Returns**:
- List of Message objects

**Example**:
```python
server = get_message_server()
messages = server.get_messages_for("Bob")
for msg in messages:
    print(f"{msg.sender}: {msg.text}")
```

#### `get_message_server() -> MessageServer`

Get global message server singleton.

**Returns**:
- Singleton MessageServer instance

**Example**:
```python
server = get_message_server()
msg_count = server.get_message_count("Alice")
```

---

## Examples

### Example 1: Encoding a Simple Message

```python
from binary_utils import text_to_binary, binary_to_2bit_chunks
from quantum_protocol import get_protocol

# Message to encode
message = "A"

# Step 1: Convert to binary
binary = text_to_binary(message)
print(f"Binary: {binary}")  # 01000001

# Step 2: Split into chunks
chunks = binary_to_2bit_chunks(binary)
print(f"Chunks: {chunks}")  # ['01', '00', '00', '01']

# Step 3: Quantum encode each chunk
protocol = get_protocol()
results = []
for chunk in chunks:
    result = protocol.encode_and_decode_bits(chunk)
    results.append(result)
    print(f"{chunk} → {result}")

# Step 4: Reconstruct
encoded_binary = "".join(results)
print(f"Encoded binary: {encoded_binary}")
```

### Example 2: Full Message Flow

```python
from message_handler import get_message_server
from binary_utils import text_to_binary, binary_to_2bit_chunks
from quantum_protocol import get_protocol

# Get server and protocol
server = get_message_server()
protocol = get_protocol()

# Alice sends message
message = "Hi"
binary = text_to_binary(message)
chunks = binary_to_2bit_chunks(binary)

# Process through quantum channel
bits_data = []
for chunk in chunks:
    result = protocol.encode_and_decode_bits(chunk)
    gate = get_encoding_gate(chunk)
    bits_data.append((chunk, gate, result))

# Send message
server.send_message("Alice", message, bits_data)

# Bob reads message
bob_messages = server.get_messages_for("Bob")
print(f"Bob has {len(bob_messages)} messages")

for msg in bob_messages:
    print(f"From {msg.sender}: {msg.text}")
```

### Example 3: Understanding Bell States

```python
from quantum_protocol import SuperdenseCodingProtocol
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister

protocol = SuperdenseCodingProtocol()

# Create circuit for |Φ+⟩
qr = QuantumRegister(2, 'q')
cr = ClassicalRegister(2, 'c')
qc = QuantumCircuit(qr, cr)

# Prepare Bell state
protocol.create_bell_state(qc, 0, 1)

# Print circuit
print(qc)
# Output:
#      ┌───┐
# q_0: ┤ H ├──■──
#      └─┬─┘┌─┴─┐
# q_1: ──┤ X ├
#         └───┘
```

---

## Debugging Guide

### Common Issues

#### Issue 1: "Module not found" errors

**Error**: `ModuleNotFoundError: No module named 'qiskit'`

**Solution**:
```bash
pip install qiskit qiskit-aer
```

#### Issue 2: Two users not seeing each other's messages

**Cause**: Running two different Streamlit instances instead of same server

**Solution**:
1. Start one Streamlit server: `streamlit run main.py`
2. Open in two browser tabs (both get same server instance)
3. Select different roles in each tab

**Wrong Way**:
```bash
# Terminal 1
streamlit run main.py   # Starts on port 8501

# Terminal 2
streamlit run main.py   # Starts on port 8502 (different server!)
```

**Right Way**:
```bash
# Terminal
streamlit run main.py   # Starts on port 8501

# Browser Tab 1
http://localhost:8501   # Select Alice

# Browser Tab 2
http://localhost:8501   # Select Bob (same server!)
```

#### Issue 3: Messages appear only sometimes

**Cause**: Streamlit reruns entire script on each interaction

**Solution**: This is expected behavior. Messages are stored in global state, which persists across reruns. The UI refreshes to show current state.

#### Issue 4: "Quantum circuit error" when sending message

**Cause**: Potentially invalid message (empty string, special characters)

**Solution**:
1. Check message is not empty
2. Ensure message uses ASCII characters
3. Check logs for specific error

#### Issue 5: Port 8501 already in use

**Error**: `Port 8501 is already in use`

**Solution**:
```bash
# Use different port
streamlit run main.py --server.port 8502

# Or kill process using port 8501
lsof -ti:8501 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :8501    # Windows
```

### Debugging Tips

#### Enable Streamlit Verbose Logging

```bash
streamlit run main.py --logger.level=debug
```

#### Add Debug Prints

Edit `main.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)

# In message sending:
print(f"DEBUG: Encoding message: {message_text}")
print(f"DEBUG: Binary: {binary}")
print(f"DEBUG: Chunks: {chunks}")
```

#### Verify Global State

```python
from message_handler import get_message_server

server = get_message_server()
print(f"Alice's messages: {len(server.alice_messages)}")
print(f"Bob's messages: {len(server.bob_messages)}")
```

#### Test Quantum Protocol

```python
from quantum_protocol import get_protocol

protocol = get_protocol()

# Test each bit encoding
for bits in ["00", "01", "10", "11"]:
    result = protocol.encode_and_decode_bits(bits)
    print(f"Input: {bits}, Output: {result}, Match: {bits == result}")
```

#### Test Binary Conversion

```python
from binary_utils import text_to_binary, binary_to_text

test_strings = ["A", "Hi", "Hello", "ABC123"]

for s in test_strings:
    binary = text_to_binary(s)
    recovered = binary_to_text(binary)
    print(f"'{s}' → '{binary}' → '{recovered}' ✓" if s == recovered else f"✗ MISMATCH")
```

---

## Performance Considerations

### Quantum Circuit Execution Time

Each 2-bit chunk requires one full quantum circuit execution:

- **Typical execution time**: 10-50ms per chunk
- **Message "Hello"**: 5 characters × 4 chunks = 20 circuits ≈ 200-1000ms total

To optimize:

1. **Batch Processing**: Execute multiple circuits together
   ```python
   # Current: Sequential
   for chunk in chunks:
       result = protocol.encode_and_decode_bits(chunk)
   
   # Optimized: Parallel (if backend supports)
   results = protocol.encode_multiple_bits(chunks)
   ```

2. **Use GPU**: Enable GPU acceleration if available
   ```python
   from qiskit_aer import AerSimulator
   simulator = AerSimulator(device='GPU')
   ```

### Memory Usage

- **Per message**: ~1KB (text) + overhead for quantum data structures
- **Global message queue**: Grows with number of messages
- **Quantum circuit**: Minimal (2 qubits, ~10 operations)

To limit memory:

```python
# In message_handler.py
MAX_MESSAGES = 1000

if len(self.alice_messages) > MAX_MESSAGES:
    self.alice_messages.pop(0)
if len(self.bob_messages) > MAX_MESSAGES:
    self.bob_messages.pop(0)
```

---

## References

- **Qiskit Documentation**: https://qiskit.org/
- **Quantum Superdense Coding**: https://en.wikipedia.org/wiki/Superdense_coding
- **Bell States**: https://en.wikipedia.org/wiki/Bell_state
- **IBM Quantum Learning**: https://learning.quantum.ibm.com/

