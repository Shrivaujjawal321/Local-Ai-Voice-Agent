import logging

logger = logging.getLogger(__name__)

def transcribe_audio(file_path: str) -> str:
    """Mock transcription for demonstration."""
    logger.info(f"Mock transcribing: {file_path}")
    return "Create a python file named demo.py that prints 'Hello from the Mocked Pipeline!'"
