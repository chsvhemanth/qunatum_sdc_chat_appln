"""
Main Streamlit application for Quantum Superdense Coding Chat.
Orchestrates the UI, message handling, and quantum protocol.
"""

import streamlit as st
from ui_components import (
    initialize_session_state,
    role_selection_page,
    display_chat_interface,
    display_visualization_page,
    display_settings_sidebar
)
from message_handler import get_message_server
from quantum_protocol import get_protocol


def main():
    """
    Main application entry point.
    Orchestrates the overall application flow.
    """
    # Page configuration
    st.set_page_config(
        page_title="Quantum Superdense Coding Chat",
        page_icon="🌐",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS with WhatsApp-inspired theme
    st.markdown("""
    <style>
    * { margin: 0; padding: 0; }
    html, body, [data-testid="stAppViewContainer"] {
        background: #e5ddd5 !important;
        background-attachment: fixed !important;
    }
    [data-testid="stSidebar"] { background: #075e54 !important; }
    [data-testid="stSidebar"] * { color: #ffffff !important; }

    body, [data-testid="stAppViewContainer"] > *,
    p, h1, h2, h3, h4, h5, h6, span, div, label {
        color: #111b21 !important;
    }

    :root {
        --bg: #e5ddd5;
        --card: #ffffff;
        --muted: #667781;
        --text: #111b21;
        --accent: #25d366;
        --accent-2: #128c7e;
        --success: #25d366;
        --border: #e9edef;
        --bubble-me: #dcf8c6;
        --bubble-other: #ffffff;
    }

    .main { padding: 12px 16px 24px 16px; background: transparent !important; }
    .app-header {
        background: #075e54 !important;
        border: 1px solid #064e46 !important;
        border-radius: 10px;
        padding: 14px 16px;
        margin-bottom: 12px;
    }
    .app-title { font-size: 22px; font-weight: 700; color: #ffffff !important; margin: 0; }
    .app-subtitle { color: #cfe7e2 !important; margin: 4px 0 0 0; font-size: 13px; }
    .section-title { font-size: 16px; font-weight: 600; color: #111b21 !important; margin: 10px 0 6px 0; }
    .card {
        background: var(--card) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px;
        padding: 12px 14px;
    }
    .chat-bubble {
        background: var(--bubble-other);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 8px 10px;
        margin: 6px 0;
        color: #111b21 !important;
        box-shadow: 0 1px 1px rgba(0,0,0,0.05);
    }
    .chat-bubble.me {
        background: var(--bubble-me) !important;
        border: 1px solid #cdebb0;
        color: #111b21 !important;
    }
    .chat-meta { color: #667781 !important; font-size: 12px; margin-bottom: 4px; }
    .pill {
        display: inline-block;
        padding: 3px 8px;
        border-radius: 999px;
        background: #128c7e;
        color: #ffffff !important;
        border: 1px solid #0f7a6e;
        font-size: 11px;
    }
    /* Hide input labels completely */
    label { display: none !important; }
    /* Style input fields */
    input[type="text"],
    input[type="password"],
    textarea,
    [data-baseweb="input"] {
        background: #ffffff !important;
        color: #111b21 !important;
        border: 1px solid #e9edef !important;
        border-radius: 8px !important;
    }
    input[type="text"]::placeholder {
        color: #667781 !important;
    }
    /* Style buttons */
    .stButton > button {
        background: #25d366 !important;
        color: #ffffff !important;
        border: 1px solid #1bb954 !important;
        border-radius: 8px;
        font-weight: 600;
    }
    .stButton > button:hover {
        background: #1bb954 !important;
        border-color: #159a45 !important;
    }
    .stTabs [data-baseweb="tab-list"] button { font-size: 15px; color: #111b21; }
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] { color: #075e54; border-bottom: 3px solid #25d366; }
    .stDivider { border-color: #e9edef !important; }

    /* WhatsApp header row */
    .wa-header {
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .wa-avatar {
        width: 36px;
        height: 36px;
        border-radius: 50%;
        border: 2px solid rgba(255,255,255,0.4);
        object-fit: cover;
    }
    .wa-name { color: #ffffff !important; font-weight: 600; font-size: 16px; }
    .wa-status { color: #cfe7e2 !important; font-size: 12px; }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    initialize_session_state()
    
    # Display settings sidebar
    display_settings_sidebar()
    
    # Main content - tabs for different sections
    if st.session_state.current_role is None:
        # Show role selection
        role_selection_page()
    else:
        # Initialize servers only after role selection
        _ = get_message_server()
        _ = get_protocol()
        
        # Show chat or visualization based on selection
        role = st.session_state.current_role
        
        main_tabs = st.tabs(["💬 Chat", "🔬 Visualization"])
        
        with main_tabs[0]:
            display_chat_interface(role)
        
        with main_tabs[1]:
            # Lazy load visualization tab
            display_visualization_page()


if __name__ == "__main__":
    main()
