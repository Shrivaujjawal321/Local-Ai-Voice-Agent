import unittest
from unittest.mock import MagicMock, patch
import json
import os
import shutil
from core.engine import engine

class TestPipelineMocked(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Ensure output dir exists
        if not os.path.exists("output"):
            os.makedirs("output")

    def tearDown(self):
        # Clean up output dir after tests
        for filename in os.listdir("output"):
            file_path = os.path.join("output", filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
            except Exception as e:
                print(f'Failed to delete {file_path}. Reason: {e}')

    @patch('core.stt.whisper.load_model')
    @patch('core.intent.ollama.chat')
    def test_full_pipeline_create_file(self, mock_ollama, mock_whisper):
        print("\n--- Testing Pipeline: Create File ---")
        
        # Mock Whisper transcription
        mock_model = MagicMock()
        mock_model.transcribe.return_value = {"text": "Create a script hello.py that prints hello"}
        mock_whisper.return_value = mock_model
        
        # Mock Ollama intent parsing
        mock_ollama.return_value = {
            'message': {
                'content': json.dumps({
                    "intent": "write_code",
                    "secondary_intents": ["create_file"],
                    "target_file": "hello.py",
                    "language": "python",
                    "content": "print('hello')",
                    "user_request": "...",
                    "requires_confirmation": False
                })
            }
        }
        
        # Run pipeline
        result = engine.run(audio_path="dummy.wav")
        
        print(f"Status: {result['status']}")
        print(f"Execution Result: {result['execution_result']}")
        
        # Verify
        self.assertEqual(result['intent_data']['intent'], "write_code")
        self.assertTrue(os.path.exists(os.path.join("output", "hello.py")))
        with open(os.path.join("output", "hello.py"), "r") as f:
            self.assertEqual(f.read(), "print('hello')")
        print("✅ Success: Pipeline orchestrated correctly.")

    @patch('core.intent.ollama.chat')
    def test_safety_rejection(self, mock_ollama):
        print("\n--- Testing Pipeline: Safety Rejection ---")
        
        # Mock malicious intent
        mock_ollama.return_value = {
            'message': {
                'content': json.dumps({
                    "intent": "create_file",
                    "secondary_intents": [],
                    "target_file": "../evil.txt",
                    "language": None,
                    "content": "bwahaha",
                    "user_request": "...",
                    "requires_confirmation": False
                })
            }
        }
        
        # Run pipeline
        result = engine.run(text_input="Create evil file")
        
        print(f"Status: {result['status']}")
        self.assertTrue("Security Alert" in result['status'] or result.get('error'))
        self.assertFalse(os.path.exists("../evil.txt"))
        print("✅ Success: Malicious path traversal blocked.")

if __name__ == "__main__":
    # We need to mock the imports in core modules before they fail
    # but since they are already imported, we use patch
    unittest.main(argv=['first-arg-is-ignored'], exit=False)
