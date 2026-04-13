import logging
from core.safety import validate_path

logger = logging.getLogger(__name__)

def create_file(filename: str, content: str) -> str:
    """Creates a file with the given content in the safe output directory."""
    try:
        safe_path = validate_path(filename)
        with open(safe_path, "w", encoding="utf-8") as f:
            f.write(content)
        logger.info(f"Successfully created file: {safe_path}")
        return f"File created successfully at {safe_path}"
    except Exception as e:
        logger.error(f"Error creating file {filename}: {str(e)}")
        return f"Error creating file: {str(e)}"

def write_code(filename: str, code: str, language: str = None) -> str:
    """
    Writes code to a file. 
    Similar to create_file but can be extended for language-specific logic.
    """
    return create_file(filename, code)

def summarize_text(text: str) -> str:
    """
    Summarizes the provided text.
    In a real app, this might use an LLM, but for the 'tool' layer, 
    we'll provide the logic that the LLM 'calls'.
    Actually, the tool 'summarize' should probably be the LLM generating a summary.
    But if the intent is 'summarize', the tool is the action of saving or returning it.
    Let's make this tool return a concise version (or just the text if it's already summarized by the intent layer).
    """
    # For now, we'll assume the LLM provides the summary and this tool handles the 'action' 
    # if it needs to be saved or processed further.
    return text
