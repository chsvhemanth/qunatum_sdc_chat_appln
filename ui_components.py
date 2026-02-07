"""
UI components for the Streamlit quantum chat application.
Handles the chat interface, role selection, and message display.
"""

import streamlit as st
import html
import base64
from typing import List, Tuple
from message_handler import get_message_server, Message
from quantum_protocol import get_protocol
from binary_utils import (
    text_to_binary, binary_to_2bit_chunks, binary_to_text, chunks_to_binary,
    get_encoding_gate
)


def initialize_session_state():
    """
    Initialize Streamlit session state variables.
    """
    if "role_selected" not in st.session_state:
        st.session_state.role_selected = None
    
    if "current_role" not in st.session_state:
        st.session_state.current_role = None
    
    if "message_input" not in st.session_state:
        st.session_state.message_input = ""
    
    if "last_message_count" not in st.session_state:
        st.session_state.last_message_count = 0
    
    if "show_visualization" not in st.session_state:
        st.session_state.show_visualization = False
    
    if "show_circuit_detail" not in st.session_state:
        st.session_state.show_circuit_detail = False

    if "fast_encoding" not in st.session_state:
        st.session_state.fast_encoding = True


def role_selection_page():
    """
    Display role selection interface.
    Allows user to choose between Alice and Bob.
    
    Returns:
        Selected role as string or None
    """
    st.markdown("""
    <div class="app-header">
        <div class="wa-header">
            <div class="wa-name">WhatsApp-style Quantum Chat</div>
        </div>
        <div class="app-subtitle">Choose a role to start messaging</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Select your profile</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("**Alice**")
        st.caption("Chat with Alex")
        if st.button("👩‍🔬 Continue as Alice", use_container_width=True, key="alice_btn"):
            st.session_state.current_role = "Alice"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("**Bob**")
        st.caption("Chat with Alice")
        if st.button("👨‍🔬 Continue as Bob", use_container_width=True, key="bob_btn"):
            st.session_state.current_role = "Bob"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Info about the protocol
    with st.expander("ℹ️ About Quantum Superdense Coding"):
        st.markdown("""
        **Quantum Superdense Coding** is a quantum communication protocol that allows
        Alice to transmit 2 classical bits to Bob by sending only 1 qubit.
        
        - **Alice** encodes her message into quantum states
        - **Bob** decodes the quantum states to recover the message
        - **Communication** happens through a shared quantum channel (simulated)
        
        How it works:
        1. Messages are converted to binary (8 bits per character)
        2. Binary is split into 2-bit chunks
        3. Each chunk is encoded using quantum gates
        4. Measurement reveals the original 2 bits
        
        **Try opening this chat in two different browser windows/tabs to simulate
        two separate users on different devices!**
        """)
    
    return None


def display_chat_interface(role: str):
    """
    Display the main chat interface for the given role.
    
    Args:
        role: "Alice" or "Bob"
    """
    message_server = get_message_server()
    protocol = get_protocol()
    
    # Header
    recipient = "Bob" if role == "Alice" else "Alice"
    contact_name = "Bob" if role == "Alice" else "Alice"
    avatar_uri = _avatar_data_uri(contact_name, "#128c7e")
    st.markdown("""
    <div class="app-header">
        <div class="wa-header">
            <img class="wa-avatar" src="{avatar}" />
            <div>
                <div class="wa-name">{contact}</div>
                <div class="wa-status">online • secure quantum chat</div>
            </div>
        </div>
    </div>
    """.format(contact=contact_name, avatar=avatar_uri), unsafe_allow_html=True)
    
    # Message composition area
    st.markdown("<div class='section-title'>Type a message</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        message_text = st.text_input(
            label="Message",
            key=f"message_input_{role}",
            placeholder="Enter your quantum message...",
            label_visibility="hidden"
        )
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        send_button = st.button("📤 Send", use_container_width=True, key=f"send_btn_{role}")
    
    # Process message sending
    if send_button and message_text:
        with st.spinner("⚡ Encoding and sending..."):
            try:
                # Convert message to binary and process through superdense coding
                bits_data = _process_message_quantum(message_text, protocol, st.session_state.fast_encoding)
                
                # Send message through server
                message_server.send_message(role, message_text, bits_data)
                
                st.success(f"✅ Message sent to {recipient} via quantum channel!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Error sending message: {e}")
    
    # Message display area
    st.markdown(f"<div class='section-title'>Chat with {contact_name}</div>", unsafe_allow_html=True)
    
    messages = message_server.get_messages_for(role)
    
    if messages:
        for idx, msg in enumerate(messages):
            with st.container():
                is_me = msg.sender.lower() == role.lower()
                _render_message_bubble(msg, is_me)

                # Optional: Show quantum details
                if msg.bits_data and st.checkbox(
                    "📊 Show quantum details",
                    key=f"show_details_{role}_{idx}",
                    value=False
                ):
                    _display_message_quantum_details(msg)
                
                st.divider()
    else:
        st.info(f"No messages from {recipient} yet. Wait for {recipient} to send a message!")
    
    # Auto-refresh every 10 milliseconds (as requested)
    import time
    
    current_count = len(messages)
    
    # Show refresh controls
    col1, col2 = st.columns([3, 1])
    with col1:
        st.caption(f"💫 Messages: {current_count} | Auto-refreshing every 10ms...")
    with col2:
        if st.button("🔄 Refresh", key=f"refresh_{role}", use_container_width=True):
            st.rerun()
    
    time.sleep(0.01)
    st.rerun()


def _process_message_quantum(message_text: str, protocol, fast_mode: bool) -> List[Tuple[str, str, str]]:
    """
    Process a message through the quantum superdense coding protocol.
    
    Args:
        message_text: Text message to send
        protocol: SuperdenseCodingProtocol instance
        
    Returns:
        List of (original_bits, gate, measured_bits) tuples for each chunk
    """
    # Convert to binary
    binary = text_to_binary(message_text)
    
    # Split into 2-bit chunks
    chunks = binary_to_2bit_chunks(binary)
    
    # Process each chunk through quantum protocol
    bits_data = []
    for idx, chunk in enumerate(chunks):
        gate = get_encoding_gate(chunk)
        if fast_mode:
            # Fast deterministic path (superdense coding is noiseless in simulation)
            measured = chunk
            if idx == 0:
                # Update last circuit for visualization without running simulator
                protocol.prepare_circuit(chunk)
        else:
            measured = protocol.encode_and_decode_bits(chunk)
        bits_data.append((chunk, gate, measured))
    
    return bits_data


def _render_message_bubble(message: Message, is_me: bool):
    """
    Render a styled chat bubble for a message.
    """
    align = "right" if is_me else "left"
    bubble_class = "chat-bubble me" if is_me else "chat-bubble"
    meta = f"{message.sender} • {message.timestamp.strftime('%H:%M:%S')}"
    safe_text = html.escape(message.text)
    st.markdown(
        f"""
        <div style="text-align:{align};">
            <div class="chat-meta">{meta}</div>
            <div class="{bubble_class}" style="display:inline-block; max-width: 85%; text-align:left;">
                {safe_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def _avatar_data_uri(name: str, color: str) -> str:
    """
    Generate a circular SVG avatar as a data URI.
    """
    initials = "".join([part[0] for part in name.split() if part]).upper()[:2]
    svg = f"""
    <svg xmlns='http://www.w3.org/2000/svg' width='80' height='80'>
      <circle cx='40' cy='40' r='40' fill='{color}' />
      <text x='50%' y='54%' text-anchor='middle' font-size='32' fill='white' font-family='Arial' dy='.1em'>{initials}</text>
    </svg>
    """
    b64 = base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{b64}"


def _display_message_quantum_details(message: Message):
    """
    Display quantum encoding/decoding details for a message.
    
    Args:
        message: Message object with bits_data
    """
    st.markdown("#### 🔬 Quantum Details")
    
    if message.bits_data:
        # Create detailed breakdown
        details = []
        for idx, (orig, gate, measured) in enumerate(message.bits_data):
            details.append({
                "Chunk": idx + 1,
                "Original Bits": orig,
                "Encoding Gate": gate,
                "Measured Result": measured
            })
        
        st.table(details)
        
        # Show reconstruction
        original_binary = "".join([bits[0] for bits in message.bits_data])
        measured_binary = "".join([bits[2] for bits in message.bits_data])
        
        cols = st.columns(2)
        with cols[0]:
            st.write("**Original Binary:**")
            st.code(original_binary)
        
        with cols[1]:
            st.write("**Measured Binary:**")
            st.code(measured_binary)
        
        # Verification
        if original_binary == measured_binary:
            st.success("✅ Quantum transmission successful - bits match!")
        else:
            st.warning("⚠️ Bit mismatch - this can happen with real quantum systems (decoherence)")


def display_visualization_page():
    """
    Display the dedicated visualization page for understanding quantum mechanics.
    Lazy loads visualization module to improve startup speed.
    """
    st.markdown("## 🔬 Quantum Mechanics Visualization")
    
    st.markdown("""
    This page allows you to understand how quantum superdense coding works internally.
    You can:
    - View quantum circuit diagrams
    - See step-by-step encoding/decoding
    - Understand the mathematics behind the protocol
    """)
    
    tabs = st.tabs(["Protocol Overview", "Circuit Visualization", "Live Testing", "Theory"])
    
    with tabs[0]:
        try:
            from visualization import display_circuit_explanation
            display_circuit_explanation()
        except Exception as e:
            st.warning(f"Could not load circuit explanation: {e}")
    
    with tabs[1]:
        try:
            from visualization import display_quantum_circuit_visualization
            st.markdown("### Latest Circuit from Message Processing")
            display_quantum_circuit_visualization()
        except Exception as e:
            st.info("No circuits to visualize yet. Send a message first!")
    
    with tabs[2]:
        st.markdown("### Test Superdense Coding")
        
        test_bits = st.radio(
            "Select 2-bit message to encode:",
            options=["00", "01", "10", "11"],
            format_func=lambda x: f"{x} (I)" if x == "00" else (
                f"{x} (X)" if x == "01" else (
                    f"{x} (Z)" if x == "10" else f"{x} (XZ)"
                )
            ),
            key="test_bits_radio"
        )
        
        if st.button("🚀 Execute Quantum Circuit", key="exec_circuit_btn"):
            protocol = get_protocol()
            
            with st.spinner("⚡ Running quantum simulation..."):
                try:
                    measured = protocol.encode_and_decode_bits(test_bits)
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Input", test_bits)
                    
                    with col2:
                        st.metric("Gate Applied", _get_gate_name(test_bits))
                    
                    with col3:
                        st.metric("Measured", measured, delta="Success ✓" if measured == test_bits else "Mismatch ⚠")
                    
                    # Show circuit
                    circuit = protocol.get_circuit_diagram()
                    if circuit:
                        st.code(str(circuit), language="")
                
                except Exception as e:
                    st.error(f"Error running circuit: {e}")
    
    with tabs[3]:
        try:
            from visualization import display_encoding_decoding_process
            
            test_message = st.text_input(
                "Enter a message to visualize encoding process:",
                value="Hi",
                key="test_message_input"
            )
        
            if test_message:
                display_encoding_decoding_process(test_message)
                
                # Show visual circuit generation
                from visualization import create_circuit_for_message
                create_circuit_for_message(test_message, show_all=True)
        except Exception as e:
            st.warning(f"Could not load encoding visualization: {e}")


def _get_gate_name(bits: str) -> str:
    """Get gate name for a 2-bit string."""
    gates = {"00": "I", "01": "X", "10": "Z", "11": "XZ"}
    return gates.get(bits, "Unknown")


def display_settings_sidebar():
    """
    Display settings in the sidebar.
    """
    with st.sidebar:
        st.markdown("### ⚙️ Settings")

        st.toggle(
            "⚡ Fast encoding (skip simulator)",
            key="fast_encoding",
            help="Greatly speeds up sending by using deterministic decoding. Visualization still works."
        )
        
        if st.button("🔄 Change Role", use_container_width=True, key="change_role_btn"):
            st.session_state.current_role = None
            st.rerun()
        
        if st.button("🗑️ Clear All Messages", use_container_width=True, key="clear_messages_btn"):
            get_message_server().clear_messages()
            st.success("Messages cleared!")
            st.rerun()
        
        st.divider()
        
        with st.expander("📚 How to Use", expanded=False):
            st.markdown("""
            1. **Select a role** (Alice or Bob)
            2. **Type your message** and click Send
            3. **Open chat in another browser window** and select the other role
            4. **Both users see each other's messages** in real-time
            5. **Use Visualization tab** to understand quantum mechanics
            
            **💡 Tip:** For best experience, open two browser tabs/windows side by side!
            """)
        
        st.divider()
        
        st.markdown("### 📊 System Status")
        server = get_message_server()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Alice's Inbox", server.get_message_count("Alice"))
        with col2:
            st.metric("Bob's Inbox", server.get_message_count("Bob"))
