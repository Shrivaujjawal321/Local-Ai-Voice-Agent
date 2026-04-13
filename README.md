# Local AI Voice Agent MVP

A production-quality, voice-controlled local AI agent built with Python, Streamlit, and Whisper.

## 🚀 Features
- **Voice Transcription**: Local STT using OpenAI Whisper.
- **Intent Detection**: Structured JSON-based routing using local LLM (Ollama).
- **Safe Execution**: Strict path validation prevents writing outside the `output/` directory.
- **Modular Pipeline**: Transcription -> Intent Analysis -> Tool Routing -> Execution.
- **Interactive UI**: Real-time feedback of each pipeline stage.

## 🛠️ Tech Stack
- **UI**: Streamlit
- **STT**: `openai-whisper`
- **LLM**: `Ollama` (llama3)
- **Audio**: `pydub`, `sounddevice`
- **Orchestration**: Custom Python Engine

## 📋 Prerequisites
1. **FFmpeg**: Required for audio processing.
   - Windows: `choco install ffmpeg`
   - Mac: `brew install ffmpeg`
2. **Ollama**: Required for local intent parsing.
   - Install from [ollama.com](https://ollama.com)
   - Pull the model: `ollama pull llama3`

## 🏃 Getting Started
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the App**:
   ```bash
   streamlit run app.py
   ```

## 🛡️ Safety Design
The system implements a zero-trust path validation layer in `core/safety.py`. All file creation and modification actions are strictly confined to the `output/` directory using absolute path resolution and prefix checking. Any attempt to use path traversal (e.g., `../etc/passwd`) will be caught and blocked.

## 🔄 Local vs API Tradeoffs
- **Local (Chosen)**: Privacy-focused, zero latency costs (bandwidth), works offline. Requires decent GPU/CPU.
- **API (Fallback)**: Faster on low-end hardware, but introduces privacy concerns and recurring costs.

## 📸 Sample Demo Flow
1. **Input**: "Create a python file named fib.py that handles the Fibonacci sequence."
2. **Pipeline**:
   - Transcribes voice to text.
   - LLM detects `write_code` intent.
   - Tool saves `fib.py` to `output/fib.py`.
   - UI shows results and code preview.
