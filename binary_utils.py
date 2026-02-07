"""
Binary conversion utilities for quantum superdense coding.
Handles conversion between text, binary, and 2-bit chunks.
"""


def text_to_binary(text: str) -> str:
    """
    Convert text to 8-bit ASCII binary representation.
    
    Args:
        text: Input text string
        
    Returns:
        Binary string where each character is represented as 8 bits
    """
    binary = ""
    for char in text:
        # Convert character to 8-bit binary (without '0b' prefix)
        binary += format(ord(char), '08b')
    return binary


def binary_to_text(binary: str) -> str:
    """
    Convert 8-bit ASCII binary representation back to text.
    
    Args:
        binary: Binary string where each 8 bits represents a character
        
    Returns:
        Decoded text string
    """
    text = ""
    # Process binary in 8-bit chunks
    for i in range(0, len(binary), 8):
        if i + 8 <= len(binary):
            byte = binary[i:i+8]
            # Convert 8-bit binary to character
            text += chr(int(byte, 2))
    return text


def binary_to_2bit_chunks(binary: str) -> list:
    """
    Split binary string into 2-bit chunks.
    Pads with zeros if necessary to ensure complete 2-bit chunks.
    
    Args:
        binary: Binary string
        
    Returns:
        List of 2-bit strings
    """
    # Pad binary string to ensure length is multiple of 2
    if len(binary) % 2 != 0:
        binary += "0"
    
    chunks = []
    for i in range(0, len(binary), 2):
        chunks.append(binary[i:i+2])
    return chunks


def chunks_to_binary(chunks: list) -> str:
    """
    Concatenate 2-bit chunks back into a binary string.
    
    Args:
        chunks: List of 2-bit strings
        
    Returns:
        Concatenated binary string
    """
    return "".join(chunks)


# Mapping for superdense coding protocol
# Each 2-bit combination maps to a specific gate operation
ENCODING_MAP = {
    "00": "I",   # Identity
    "01": "X",   # Pauli-X
    "10": "Z",   # Pauli-Z
    "11": "XZ",  # X followed by Z
}

DECODING_MAP = {
    "00": "00",  # Bell state |Φ+⟩
    "01": "01",  # Bell state |Φ-⟩
    "10": "10",  # Bell state |Ψ+⟩
    "11": "11",  # Bell state |Ψ-⟩
}


def get_encoding_gate(bits: str) -> str:
    """
    Get the gate operation for a 2-bit chunk.
    
    Args:
        bits: 2-bit string
        
    Returns:
        Gate operation string
    """
    return ENCODING_MAP.get(bits, "I")
