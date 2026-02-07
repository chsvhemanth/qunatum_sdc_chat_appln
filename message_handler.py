"""
Server-side message handler with global in-memory state.
Manages message queues for Alice and Bob without any persistence.
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from datetime import datetime
import threading


@dataclass
class Message:
    """Data class representing a single message."""
    sender: str  # "Alice" or "Bob"
    text: str
    timestamp: datetime
    bits_data: List[Tuple[str, str, str]] = None  # (original_bits, gate, measured_bits)


class MessageServer:
    """
    In-memory message server for quantum chat.
    
    This class maintains all message state in memory only.
    No persistence, no database, no files.
    """
    
    def __init__(self):
        """Initialize the message server with empty message queues."""
        # Message queues: Alice's messages visible to Bob and vice versa
        self.alice_messages = []  # Messages sent by Alice (visible to Bob)
        self.bob_messages = []    # Messages sent by Bob (visible to Alice)
        
        # Lock for thread-safe operations
        self.lock = threading.RLock()
    
    def send_message(self, sender: str, text: str, bits_data: List[Tuple[str, str, str]] = None) -> Message:
        """
        Send a message from Alice or Bob.
        
        Args:
            sender: "Alice" or "Bob"
            text: Message text
            bits_data: Optional list of (original_bits, gate, measured_bits) tuples
            
        Returns:
            Message object that was created
        """
        with self.lock:
            message = Message(
                sender=sender,
                text=text,
                timestamp=datetime.now(),
                bits_data=bits_data
            )
            
            if sender.lower() == "alice":
                # Alice's message goes to Bob's queue
                self.bob_messages.append(message)
            elif sender.lower() == "bob":
                # Bob's message goes to Alice's queue
                self.alice_messages.append(message)
            
            return message
    
    def get_messages_for(self, recipient: str) -> List[Message]:
        """
        Get all messages for a recipient.
        
        Args:
            recipient: "Alice" or "Bob"
            
        Returns:
            List of Message objects
        """
        with self.lock:
            if recipient.lower() == "alice":
                return self.alice_messages.copy()
            elif recipient.lower() == "bob":
                return self.bob_messages.copy()
            return []
    
    def get_message_count(self, recipient: str) -> int:
        """
        Get count of messages for a recipient.
        
        Args:
            recipient: "Alice" or "Bob"
            
        Returns:
            Number of messages
        """
        with self.lock:
            if recipient.lower() == "alice":
                return len(self.alice_messages)
            elif recipient.lower() == "bob":
                return len(self.bob_messages)
            return 0
    
    def clear_messages(self):
        """
        Clear all messages from the server.
        Used mainly for testing or resetting the server.
        """
        with self.lock:
            self.alice_messages = []
            self.bob_messages = []
    
    def get_latest_message(self, recipient: str) -> Message:
        """
        Get the most recent message for a recipient.
        
        Args:
            recipient: "Alice" or "Bob"
            
        Returns:
            Latest Message object or None if no messages
        """
        with self.lock:
            messages = self.get_messages_for(recipient)
            return messages[-1] if messages else None


# Global message server instance
_message_server_instance = None


def get_message_server() -> MessageServer:
    """
    Get or create the global message server instance.
    Ensures singleton pattern - all sessions use the same server.
    
    Returns:
        MessageServer instance
    """
    global _message_server_instance
    if _message_server_instance is None:
        _message_server_instance = MessageServer()
    return _message_server_instance
