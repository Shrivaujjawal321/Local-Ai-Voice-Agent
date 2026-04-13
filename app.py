import streamlit as st
import os
import time
import logging
from core.engine import engine
from config import OUTPUT_DIR
from streamlit_mic_recorder import mic_recorder

# Set up logging to streamlit
logging.basicConfig(level=logging.INFO)

st.set_page_config(
    page_title="Local AI Voice Agent",
    page_icon="🎙️",
    layout="wide"
)

# Custom CSS for premium look
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=JetBrains+Mono:wght@400;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at 50% 50%, #1a1c2c 0%, #0e1117 100%);
        color: #e0e6ed;
    }
    
    .main-card {
        background-color: rgba(30, 34, 52, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        transition: transform 0.3s ease;
    }
    
    .main-card:hover {
        border-color: rgba(76, 175, 80, 0.4);
    }
    
    h1, h2, h3 {
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #ffffff, #a5aabf);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .pipeline-step {
        padding: 12px 16px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.03);
        border-left: 4px solid #4CAF50;
        margin-bottom: 12px;
    }
    
    .stButton>button {
        border-radius: 10px;
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        border: none;
        box-shadow: 0 4px 14px 0 rgba(76, 175, 80, 0.39);
        transition: all 0.2s ease !important;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🎙️ Local AI Voice Agent")
st.markdown("<p style='color: #a5aabf; font-size: 1.1em;'>The next generation of private, voice-controlled automation.</p>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar for history and settings
with st.sidebar:
    st.markdown("## ⚙️ Dashboard")
    st.info(f"**Safe Path:** `{OUTPUT_DIR}`")
    
    with st.expander("🛠️ Control Center", expanded=False):
        if st.button("🧹 Clear History"):
            engine.history = []
            st.success("History cleared!")
            st.rerun()

    st.markdown("---")
    st.markdown("## 📜 Activity Log")
    if not engine.history:
        st.caption("No recent activity.")
    for idx, item in enumerate(reversed(engine.history)):
        intent = item.get('intent_data', {}).get('intent', 'unknown')
        st.markdown(f"**{idx+1}.** `{intent}`")

# Main Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Input Interface")
    
    input_type = st.radio("Choose Input Method:", ["Live Microphone", "Audio File Upload", "Direct Text Input"])
    
    if input_type == "Audio File Upload":
        uploaded_file = st.file_uploader("Upload an audio file (.wav, .mp3)", type=["wav", "mp3"])
        if uploaded_file:
            st.audio(uploaded_file)
            if st.button("🚀 Process Audio", type="primary"):
                # Save temp file
                temp_path = os.path.join("temp_audio.wav")
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                with st.spinner("Processing pipeline..."):
                    result = engine.run(audio_path=temp_path)
                
                st.session_state['last_result'] = result
                
    elif input_type == "Live Microphone":
        st.info("Click to start recording. The agent will process it once you stop.")
        audio = mic_recorder(
            start_prompt="⏺️ Start Recording",
            stop_prompt="⏹️ Stop Recording",
            key='recorder'
        )
        
        if audio:
            st.audio(audio['bytes'])
            if st.button("🚀 Process Recording", type="primary"):
                # Save bytes to temp file
                temp_path = "temp_mic.wav"
                with open(temp_path, "wb") as f:
                    f.write(audio['bytes'])
                
                with st.spinner("Processing pipeline..."):
                    result = engine.run(audio_path=temp_path)
                
                st.session_state['last_result'] = result
        
    elif input_type == "Direct Text Input":
        text_input = st.text_area("Enter your command:")
        if st.button("🚀 Process Command", type="primary"):
            with st.spinner("Processing pipeline..."):
                result = engine.run(text_input=text_input)
            st.session_state['last_result'] = result

with col2:
    st.subheader("⚡ Pipeline Execution")
    
    if 'last_result' in st.session_state:
        res = st.session_state['last_result']
        
        st.markdown("<div class='main-card'>", unsafe_allow_html=True)
        
        # 1. Transcription
        st.markdown("### 📝 Transcription")
        st.info(res.get("transcription") or "Using direct text input.")
        
        # 2. Intent Analysis
        st.markdown("### 🧠 Intent Analysis")
        st.json(res.get("intent_data"))
        
        # 3. Execution Result
        st.markdown("### 🛠️ Execution Result")
        if res.get("error"):
            st.error(res.get("status"))
        else:
            st.success(f"**{res.get('status')}**")
            st.success(res.get("execution_result"))
            
            # If a file was created, show a preview
            intent_data = res.get("intent_data", {})
            if intent_data and intent_data.get("target_file"):
                file_path = os.path.join(OUTPUT_DIR, intent_data.get("target_file"))
                if os.path.exists(file_path):
                    st.markdown("#### 📄 File Preview")
                    with open(file_path, "r") as f:
                        st.code(f.read(), language=intent_data.get("language") or "text")
        
        st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.markdown("<div class='main-card' style='text-align: center; color: #a5aabf;'>", unsafe_allow_html=True)
        st.write("### Resting")
        st.write("Waiting for your next command...")
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("Built with ⚡ Ollama + Whisper + Streamlit")
