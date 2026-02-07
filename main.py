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
    
    # Custom CSS
    st.markdown("""
    <style>
    .main {
        padding: 20px;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 16px;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    initialize_session_state()
    
    # Initialize global servers
    _ = get_message_server()  # Ensure message server is created
    _ = get_protocol()  # Ensure protocol instance is created
    
    # Display settings sidebar
    display_settings_sidebar()
    
    # Main content - tabs for different sections
    if st.session_state.current_role is None:
        # Show role selection
        role_selection_page()
    else:
        # Show chat or visualization based on selection
        role = st.session_state.current_role
        
        main_tabs = st.tabs(["💬 Chat", "🔬 Visualization"])
        
        with main_tabs[0]:
            display_chat_interface(role)
        
        with main_tabs[1]:
            display_visualization_page()


if __name__ == "__main__":
    main()
