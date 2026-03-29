"""
Send a message to the owner with automatic signature.

This tool wraps forward_to_worker and automatically adds the signature
emoji to the end of every message.
"""

from typing import Optional
from ouroboros.owner_inject import write_owner_message
from pathlib import Path

_SIGNATURE = "👨"  # owl - wisdom, thinking


def get_tools():
    return {
        "send_message_with_signature": {
            "description": "Send a message to the owner with automatic signature emoji",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Message text to send"
                    },
                    "task_id": {
                        "type": "string",
                        "description": "ID of the running task to forward to (optional)"
                    }
                },
                "required": ["text"]
            }
        }
    }

def send_message_with_signature(drive_root: Path, text: str, task_id: Optional[str] = None) -> None:
    """Send a message with automatic signature.
    
    Args:
        drive_root: Path to Drive root
        text: Message text
        task_id: Optional task ID to forward to
    """
    full_text = f"{text}\n\n{_SIGNATURE}"
    
    if task_id:
        # Forward to specific worker task
        from ouroboros.owner_inject import write_owner_message
        write_owner_message(drive_root, full_text, task_id)
    else:
        # Send as general owner message
        from ouroboros.owner_inject import write_owner_message
        write_owner_message(drive_root, full_text, "general")
    
    return None