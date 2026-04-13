from core.safety import validate_path, is_safe_path
import os

def test_safety():
    print("Testing Safety Layer...")
    
    # Positive case
    path = "hello.py"
    try:
        abs_path = validate_path(path)
        print(f"✅ Safe path allowed: {abs_path}")
    except Exception as e:
        print(f"❌ Safe path blocked: {e}")

    # Negative case (Path Traversal)
    evil_path = "../pwned.txt"
    if not is_safe_path(evil_path):
        print(f"✅ Malicious path blocked: {evil_path}")
    else:
        print(f"❌ Malicious path allowed: {evil_path}")

    # Absolute path outside
    outside_path = "/tmp/test.txt"
    if not is_safe_path(outside_path):
        print(f"✅ Outside path blocked: {outside_path}")
    else:
        print(f"❌ Outside path allowed: {outside_path}")

if __name__ == "__main__":
    test_safety()
