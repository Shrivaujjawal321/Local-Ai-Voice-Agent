import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

def parse_intent(text: str) -> Dict[str, Any]:
    """Mock intent parsing for demonstration."""
    logger.info(f"Mock parsing intent for: {text}")
    
    # Simple rule-based mock for common demo commands
    if "python" in text or "script" in text:
        return {
            "intent": "write_code",
            "secondary_intents": ["create_file"],
            "target_file": "demo.py",
            "language": "python",
            "content": "print('Hello from the Mocked Pipeline!')",
            "user_request": text,
            "requires_confirmation": False
        }
    elif "summarize" in text.lower():
        return {
            "intent": "summarize",
            "secondary_intents": [],
            "target_file": "summary.txt",
            "language": None,
            "content": "This is a mocked summary of the input text provided for demonstration purposes.",
            "user_request": text,
            "requires_confirmation": False
        }
    else:
        return {
            "intent": "chat",
            "secondary_intents": [],
            "target_file": None,
            "language": None,
            "content": "I am operating in Mock Demo Mode. I can simulate creating Python files or summarizing text. Try saying 'Create a python script'!",
            "user_request": text,
            "requires_confirmation": False
        }
