import os
from config import OUTPUT_DIR

def validate_path(filename: str) -> str:
    """
    Validates that a filename is safe and returns the full path within the output directory.
    Strictly rejects any path traversal or absolute paths.
    """
    # Reject if filename contains path separators
    if "/" in filename or "\\" in filename:
        raise ValueError(f"Security Alert: Path traversal attempt detected in '{filename}'")
    
    # Construct the full path
    full_path = os.path.abspath(os.path.join(OUTPUT_DIR, filename))
    
    # Double check that the full path is indeed inside the output directory
    if not full_path.startswith(os.path.abspath(OUTPUT_DIR)):
        raise ValueError(f"Security Alert: Attempted path traversal for '{filename}'")
    
    return full_path

def is_safe_path(path: str) -> bool:
    """Checks if a path is within the allowed output directory."""
    try:
        validate_path(path)
        return True
    except ValueError:
        return False
