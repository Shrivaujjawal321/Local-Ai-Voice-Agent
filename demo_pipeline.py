import json
from core.engine import engine
import os

def run_demo():
    print("🚀 Starting Local AI Agent Functional Demo\n")
    print("="*50)

    # Scenario 1: Create a file
    print("\nScenario 1: Create a python script named hello.py")
    result1 = engine.run(text_input="Create a python script named hello.py that prints 'Hello from Local AI!'")
    print(f"Status: {result1['status']}")
    print(f"Intent detected: {result1['intent_data']['intent']}")
    print(f"Execution result: {result1['execution_result']}")
    
    # Verify file
    path = os.path.join("output", "hello.py")
    if os.path.exists(path):
        print(f"✅ Success: File created at {path}")
        with open(path, "r") as f:
            print(f"File content: {f.read()}")
    else:
        print(f"❌ Error: File not found at {path}")

    print("\n" + "="*50)

    # Scenario 2: Summarize text
    print("\nScenario 2: Summarize text")
    long_text = "Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to natural intelligence displayed by animals including humans. AI research has been defined as the field of study of intelligent agents, which refers to any system that perceives its environment and takes actions that maximize its chance of achieving its goals."
    result2 = engine.run(text_input=f"Summarize this text: {long_text}")
    print(f"Status: {result2['status']}")
    print(f"Intent detected: {result2['intent_data']['intent']}")
    print(f"Summary: {result2['execution_result']}")

    print("\n" + "="*50)

    # Scenario 3: General Chat
    print("\nScenario 3: General Chat")
    result3 = engine.run(text_input="What can you do as a local AI agent?")
    print(f"Status: {result3['status']}")
    print(f"Intent detected: {result3['intent_data']['intent']}")
    print(f"Response: {result3['execution_result']}")

    print("\n" + "="*50)
    print("\n✅ Demo Completed Successfully!")

if __name__ == "__main__":
    # Note: This requires Ollama to be running locally with llama3 model pulled.
    run_demo()
