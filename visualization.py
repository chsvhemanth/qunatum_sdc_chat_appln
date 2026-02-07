"""
Visualization components for quantum superdense coding.
Displays quantum circuits, encoding/decoding process, and step-by-step breakdown.
"""

import streamlit as st
from typing import List, Tuple
from binary_utils import (
    text_to_binary, binary_to_2bit_chunks, get_encoding_gate, ENCODING_MAP
)
from quantum_protocol import get_protocol


def display_quantum_circuit_visualization():
    """
    Display the quantum circuit used in superdense coding.
    Shows the circuit diagram with visual representation.
    """
    st.subheader("🔬 Quantum Circuit Visualization")
    
    protocol = get_protocol()
    circuit = protocol.get_circuit_diagram()
    
    if circuit is not None:
        # Display circuit as string
        st.code(str(circuit), language="")
        
        # Display circuit diagram image
        try:
            circuit_diagram = circuit.decompose().draw(output="mpl")
            st.pyplot(circuit_diagram)
        except Exception as e:
            st.warning(f"Could not render circuit diagram: {e}")
    else:
        st.info("No quantum circuit available yet. Send a message to generate a circuit.")


def display_encoding_decoding_process(message_text: str):
    """
    Display the complete encoding and decoding process step-by-step.
    
    Args:
        message_text: The message to encode
    """
    st.subheader("📊 Encoding & Decoding Process")
    
    if not message_text:
        st.info("Enter a message to see the encoding/decoding process.")
        return
    
    # Step 1: Text to Binary
    st.markdown("#### Step 1: Text to Binary (8-bit ASCII)")
    binary = text_to_binary(message_text)
    
    # Display character-by-character breakdown
    cols = st.columns(4)
    for idx, char in enumerate(message_text):
        char_binary = format(ord(char), '08b')
        col = cols[idx % 4]
        with col:
            st.code(f"'{char}' → {char_binary}\nASCII: {ord(char)}", language="")
    
    st.markdown(f"**Complete Binary:** `{binary}`")
    
    # Step 2: Binary to 2-bit chunks
    st.markdown("#### Step 2: 2-bit Chunking")
    chunks = binary_to_2bit_chunks(binary)
    
    chunks_display = " | ".join(chunks)
    st.markdown(f"**2-bit chunks:** `{chunks_display}`")
    
    # Step 3: Encoding gates
    st.markdown("#### Step 3: Quantum Gate Encoding")
    
    protocol = get_protocol()
    
    # Create table of encoding
    encoding_table = []
    for chunk_idx, chunk in enumerate(chunks):
        gate = get_encoding_gate(chunk)
        gate_description = ENCODING_MAP.get(chunk, "Unknown")
        encoding_table.append({
            "Chunk": chunk_idx + 1,
            "2-bit": chunk,
            "Gate": gate_description,
            "Operation": _get_gate_description(gate_description)
        })
    
    st.table(encoding_table)
    
    # Step 4: Bell State & Measurements
    st.markdown("#### Step 4: Superdense Coding Protocol")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Protocol Steps:**")
        st.markdown("""
        1. **Prepare Bell State** |Φ+⟩ = (|00⟩ + |11⟩)/√2
           - Apply Hadamard to qubit 0
           - Apply CNOT (control=0, target=1)
        
        2. **Alice Encodes** (applies gate to qubit 0)
           - Identity, X, Z, or XZ
        
        3. **Bob Decodes** (applies to both qubits)
           - Apply CNOT (control=0, target=1)
           - Apply Hadamard to qubit 0
        
        4. **Measure** both qubits
           - Result is the 2 encoded classical bits
        """)
    
    with col2:
        st.markdown("**Bell State Mapping:**")
        st.markdown("""
        - |Φ+⟩ → measure 00 (after Alice applies I)
        - |Ψ+⟩ → measure 01 (after Alice applies X)
        - |Φ-⟩ → measure 10 (after Alice applies Z)
        - |Ψ-⟩ → measure 11 (after Alice applies XZ)
        """)


def display_circuit_explanation():
    """
    Display detailed explanation of the quantum circuit.
    """
    st.subheader("📚 Quantum Circuit Explanation")
    
    tabs = st.tabs(["Protocol", "Gates", "Measurement", "Mathematics"])
    
    with tabs[0]:
        st.markdown("""
        ## Quantum Superdense Coding Protocol
        
        Superdense coding allows the transmission of 2 classical bits by sending only 1 qubit
        through a quantum channel, using a pre-shared entangled Bell pair.
        
        ### Key Principle
        The protocol exploits quantum entanglement to encode classical information.
        By manipulating only one qubit of an entangled pair, the state of the entire system changes
        in a way that allows Bob to distinguish between 4 different classical messages.
        
        ### Why It Works
        - Without entanglement: Could transmit at most 1 bit by manipulating 1 qubit
        - With entanglement: Can transmit 2 bits using the same 1 qubit
        - This is not forbidden by quantum mechanics or information theory
        """)
    
    with tabs[1]:
        st.markdown("""
        ## Quantum Gates Used
        
        ### Hadamard Gate (H)
        - Creates superposition: |0⟩ → (|0⟩ + |1⟩)/√2
        - Transforms: |0⟩ ↔ |1⟩ with equal amplitude
        - Matrix: ```
                  1/√2 [  1    1  ]
                       [  1   -1  ]
                  ```
        
        ### CNOT Gate (Controlled-X)
        - 2-qubit gate: flips target qubit if control qubit is |1⟩
        - Creates entanglement when applied to superposition states
        - Essential for Bell state preparation
        
        ### Pauli-X Gate
        - Bit-flip operation: |0⟩ → |1⟩, |1⟩ → |0⟩
        - Matrix: ```
                  [ 0  1 ]
                  [ 1  0 ]
                  ```
        
        ### Pauli-Z Gate
        - Phase-flip operation: |0⟩ → |0⟩, |1⟩ → -|1⟩
        - Matrix: ```
                  [ 1   0 ]
                  [ 0  -1 ]
                  ```
        """)
    
    with tabs[2]:
        st.markdown("""
        ## Measurement
        
        ### Quantum Measurement
        - Collapses superposition to definite state
        - Outcome is one of the computational basis states: |0⟩ or |1⟩
        - Probability depends on amplitude of superposition
        
        ### In Superdense Coding
        - Bob measures both qubits after decoding
        - Measurement outcome is a 2-bit classical string (00, 01, 10, or 11)
        - Each outcome corresponds to unique encoding by Alice
        """)
    
    with tabs[3]:
        st.markdown("""
        ## Mathematical Details
        
        ### Bell States
        - |Φ+⟩ = (|00⟩ + |11⟩)/√2  (No phase difference)
        - |Φ-⟩ = (|00⟩ - |11⟩)/√2  (π phase difference)
        - |Ψ+⟩ = (|01⟩ + |10⟩)/√2  (Anti-correlated)
        - |Ψ-⟩ = (|01⟩ - |10⟩)/√2  (Anti-correlated, phase)
        
        ### Encoding Operations
        - Identity I: leaves Bell state unchanged
        - Pauli-X: flips correlation
        - Pauli-Z: introduces phase difference
        - XZ (Pauli-Y up to phase): combines both transformations
        
        ### Complete Circuit
        ```
        Input: qubit 0 (Alice), qubit 1 (Bob)
        1. H(q0), CNOT(q0,q1)           → Prepare |Φ+⟩
        2. Apply gate to q0              → Encode
        3. CNOT(q0,q1), H(q0)           → Decode
        4. Measure q0, q1                → Measure
        Output: 2 classical bits
        ```
        """)


def _get_gate_description(gate: str) -> str:
    """
    Get human-readable description of a gate.
    
    Args:
        gate: Gate name
        
    Returns:
        Description string
    """
    descriptions = {
        "I": "Identity - Do nothing",
        "X": "Pauli-X - Bit flip",
        "Z": "Pauli-Z - Phase flip",
        "XZ": "Pauli-X then Pauli-Z",
    }
    return descriptions.get(gate, "Unknown")


def create_circuit_for_message(message_text: str, show_all: bool = False):
    """
    Create and display circuits for each 2-bit chunk in a message.
    
    Args:
        message_text: Message to process
        show_all: Whether to show all circuits or just summary
    """
    if not message_text:
        return
    
    st.subheader("🔄 Circuit Generation for Each Chunk")
    
    binary = text_to_binary(message_text)
    chunks = binary_to_2bit_chunks(binary)
    
    st.write(f"**Message:** {message_text}")
    st.write(f"**Binary:** {binary}")
    st.write(f"**Chunks:** {' | '.join(chunks)}")
    
    protocol = get_protocol()
    
    if show_all and len(chunks) <= 8:  # Only show all if reasonable number of circuits
        for idx, chunk in enumerate(chunks):
            with st.expander(f"Chunk {idx + 1}: {chunk}", expanded=False):
                gate = get_encoding_gate(chunk)
                st.write(f"**Gate to apply:** {gate}")
                
                # Execute circuit and show result
                try:
                    result = protocol.encode_and_decode_bits(chunk)
                    st.success(f"✓ Measurement result: {result}")
                    
                    circuit = protocol.get_circuit_diagram()
                    if circuit:
                        st.code(str(circuit), language="")
                except Exception as e:
                    st.error(f"Error processing chunk: {e}")
    else:
        st.info(f"Processing {len(chunks)} chunks silently. Enable detailed view to see each circuit.")
