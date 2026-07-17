import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.parser import parse_command
from src.executor import execute_action
from src.tts import speak
import streamlit as st
import speech_recognition as sr
import os
from datetime import datetime
import time
import json

st.toast(" VoSys is ready to take commands.", icon="🎙️")

# Page config with custom theme
st.set_page_config(
    page_title="VoSys - Voice Operating System",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for website-like appearance
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom color scheme */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --bg-dark: #0f172a;
        --bg-card: #1e293b;
    }
    
    /* Hero section */
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.4);
    }
    
    .hero h1 {
        font-size: 3.5rem;
        font-weight: 800;
        color: white;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .hero p {
        font-size: 1.3rem;
        color: #e0e7ff;
        margin-top: 0.5rem;
    }
    
    /* Command cards */
    .command-card {
        background: linear-gradient(145deg, #1e293b, #334155);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        margin-bottom: 1rem;
        border: 1px solid rgba(99, 102, 241, 0.3);
        transition: transform 0.3s ease;
    }
    
    .command-card:hover {
        transform: translateY(-5px);
        border-color: rgba(99, 102, 241, 0.6);
    }
    
    /* Stats cards */
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.3);
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Log entries */
    .log-entry {
        padding: 0.75rem;
        border-radius: 8px;
        margin-bottom: 0.5rem;
        border-left: 4px solid;
        font-family: 'Courier New', monospace;
        font-size: 0.85rem;
    }
    
    .log-success {
        background: rgba(34, 197, 94, 0.1);
        border-color: #22c55e;
    }
    
    .log-error {
        background: rgba(239, 68, 68, 0.1);
        border-color: #ef4444;
    }
    
    .log-info {
        background: rgba(59, 130, 246, 0.1);
        border-color: #3b82f6;
    }
    
    /* Feature boxes */
    .feature-box {
        background: rgba(99, 102, 241, 0.1);
        border: 2px solid rgba(99, 102, 241, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        margin: 1rem 0;
    }
    
    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* Command list */
    .command-item {
        background: rgba(99, 102, 241, 0.1);
        padding: 0.5rem 1rem;
        border-radius: 8px;
        margin-bottom: 0.5rem;
        border-left: 3px solid #667eea;
        font-size: 0.9rem;
    }
    
    /* Animations */
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .listening {
        animation: pulse 1.5s ease-in-out infinite;
    }
</style>
""", unsafe_allow_html=True)

# Full backend-supported commands (25 total)
COMMANDS_CONFIG = {
    "File Management": [
        {"command": "create file <name>", "description": "Creates a new text file"},
        {"command": "delete file <name>", "description": "Deletes a file"},
        {"command": "open file <name>", "description": "Opens a file"},
        {"command": "copy file <src> to <dst>", "description": "Copies a file"},
        {"command": "move file <src> to <dst>", "description": "Moves a file"},
        {"command": "list files", "description": "Lists all files in directory"}
    ],
    "Directory Management": [
        {"command": "change directory <name>", "description": "Changes the working directory"}
    ],
    "Process / Application Management": [
        {"command": "list processes", "description": "Shows active processes"},
        {"command": "kill process <name>", "description": "Terminates a running process"},
        {"command": "start notepad", "description": "Opens Notepad"},
        {"command": "close notepad", "description": "Closes Notepad"},
        {"command": "start calculator", "description": "Opens Calculator"},
        {"command": "close calculator", "description": "Closes Calculator"},
        {"command": "start <app/program>", "description": "Launches any program by name"}
    ],
    "System Utilities": [
        {"command": "take screenshot", "description": "Captures a screenshot"},
        {"command": "check battery", "description": "Checks battery status"},
        {"command": "open documents", "description": "Opens Documents folder"},
        {"command": "open google", "description": "Opens Google"},
        {"command": "open youtube", "description": "Opens YouTube"},
        {"command": "stop", "description": "Stops voice recognition temporarily"}
    ],
    "General Commands": [
        {"command": "hello", "description": "Greets the user"},
        {"command": "what time", "description": "Tells current time"},
        {"command": "what date", "description": "Tells current date"},
        {"command": "show my log", "description": "Displays recent logs"},
        {"command": "shutdown mini os", "description": "Exits VoSys"}
    ]
}


# Initialize session state
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'file_count' not in st.session_state:
    st.session_state.file_count = 0
if 'command_count' not in st.session_state:
    st.session_state.command_count = 0
if 'is_listening' not in st.session_state:
    st.session_state.is_listening = False
if 'stop_listening' not in st.session_state:
    st.session_state.stop_listening = False

def load_commands_from_file(filepath="commands.json"):
    """Load commands from external JSON file if it exists"""
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                return json.load(f)
    except:
        pass
    return COMMANDS_CONFIG

def add_log(message, type="info"):
    """Add a log entry with timestamp"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    st.session_state.logs.insert(0, {
        "time": timestamp,
        "message": message,
        "type": type
    })
    if len(st.session_state.logs) > 15:
        st.session_state.logs.pop()

def process_command(command):
    """Connects frontend command to backend parser and executor"""
    try:
        st.session_state.command_count += 1
        add_log(f"🎤 Received: {command}", "info")

        # Pass through backend
        parsed = parse_command(command)
        add_log(f" Parsed Action: {parsed}", "info")

        result = execute_action(parsed)
        add_log(f" Executed: {result}", "success")

        # Speak response (via backend)
        speak(result)

        return result

    except Exception as e:
        add_log(f" Error: {str(e)}", "error")
        return f" Error while processing command: {e}"

# --- Optimized Hybrid Voice Recognition (Offline + Online) ---
import json
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# ✅ Load Vosk model once globally (to avoid repeated slow loads)
VOSK_MODEL_PATH = os.path.join("models", "vosk-model-small-en-us-0.15")
vosk_model = None

if os.path.exists(VOSK_MODEL_PATH):
    vosk_model = Model(VOSK_MODEL_PATH)
    print("✅ Vosk model loaded successfully.")
else:
    print("⚠️ Vosk model not found. Please download and place in /models folder.")

def listen_for_command():
    """Efficient hybrid voice recognition (Offline Vosk + Online Google)"""
    recognizer = sr.Recognizer()
    selected_mode = st.session_state.get('recognition_mode', "Offline (Vosk)")

    try:
        if selected_mode == "Offline (Vosk)" and vosk_model:
            add_log("🎧 Listening (Offline - Vosk)", "info")
            speak("Listening in offline mode.")

            rec = KaldiRecognizer(vosk_model, 16000)
            duration = 3  # ⏱️ Shorter recording for faster response
            st.toast("🎙️ Speak now (Offline Mode)...", icon="🎧")

            # Record audio with sounddevice
            audio_data = sd.rec(int(duration * 16000), samplerate=16000, channels=1, dtype='int16')
            sd.wait()

            # Process audio
            if rec.AcceptWaveform(audio_data.tobytes()):
                result = json.loads(rec.FinalResult())
                command = result.get("text", "").strip()
            else:
                command = ""

            if command:
                add_log(f"✅ Recognized (Offline): {command}", "success")
                speak(f"You said: {command}")
                return command
            else:
                add_log("❌ Could not understand (Offline Mode)", "error")
                speak("Sorry, I couldn't hear you clearly. Please repeat.")
                return None

        else:
            # --- Online Mode (Google Speech) ---
            add_log("🌐 Listening (Online Mode - Google Speech)", "info")
            speak("Listening in online mode.")
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=1)
                st.toast("🎧 Listening... Speak clearly now.", icon="🎙️")
                audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
                command = recognizer.recognize_google(audio)
                add_log(f"✅ Recognized (Online): {command}", "success")
                speak(f"You said: {command}")
                return command

    except Exception as e:
        add_log(f"💥 Error in recognition: {str(e)}", "error")
        speak("Something went wrong while listening.")
        return None

# Hero Section
st.markdown("""
<div class="hero">
    <h1>🎙️ VoSys</h1>
    <p>Voice-Powered Operating System | Control Your Files with Your Voice</p>
</div>
""", unsafe_allow_html=True)

# --- Recognition Mode Toggle ---
st.markdown("### 🎚️ Recognition Mode")
mode = st.radio(
    "Select Voice Recognition Mode:",
    ["Offline (Vosk)", "Online (Google Speech)"],
    index=0,
    horizontal=True
)
st.session_state['recognition_mode'] = mode

# Main content area
col1, col2 = st.columns([3, 2])

with col1:
    # Voice Command Section
    st.markdown("### 🎤 Voice Command Center")
    
    voice_col1, voice_col2, voice_col3 = st.columns(3)
    
    with voice_col1:
        if st.button("🎙️ Start Listening", type="primary", use_container_width=True):
            st.session_state.is_listening = True
            with st.spinner("🎧 Listening to your command..."):
                command = listen_for_command()
                st.session_state.is_listening = False
                if command:
                    result = process_command(command)
                    st.success(result)
                else:
                    st.error("❌ No command detected.")
    
    with voice_col2:
        if st.button("⏹️ Stop Listening", use_container_width=True):
            if st.session_state.is_listening:
                st.session_state.is_listening = False
                st.info("⏹️ Listening stopped")
            else:
                st.warning("Not currently listening")
    
    with voice_col3:
        if st.button("📖 View Commands", use_container_width=True):
            st.session_state.show_commands = not st.session_state.get('show_commands', False)
    
    # Show commands section
    if st.session_state.get('show_commands', False):
        st.markdown("#### 📚 Available Commands")
        commands = load_commands_from_file()
        
        for category, cmds in commands.items():
            st.markdown(f"**{category.replace('_', ' ').title()}:**")
            for cmd in cmds:
                st.markdown(f"""
                <div class="command-item">
                    <strong>{cmd['command']}</strong> - {cmd['description']}
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Manual Input Section
    st.markdown("### ⌨️ Manual Command Input")
    text_command = st.text_input("", placeholder="Type your command here... (e.g., create file myfile.txt)", label_visibility="collapsed")
    if st.button("▶️ Execute Command", use_container_width=True):
        if text_command:
            result = process_command(text_command)
            st.info(result)
    
    st.markdown("---")
    
    # Stats Dashboard
    st.markdown("### 📊 System Analytics")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{datetime.now().strftime("%b %d")}</div>
            <div class="stat-label">Current Date</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{datetime.now().strftime("%I:%M %p")}</div>
            <div class="stat-label">Current Time</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{st.session_state.command_count}</div>
            <div class="stat-label">Commands Executed</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{st.session_state.file_count}</div>
            <div class="stat-label">Files Created</div>
        </div>
        """, unsafe_allow_html=True)

with col2:
    # Activity Log - Smaller size
    st.markdown("### 📋 Activity Log")
    
    if st.button("🗑️ Clear Logs", use_container_width=True):
        st.session_state.logs = []
        st.rerun()
    
    log_container = st.container(height=250)
    with log_container:
        if st.session_state.logs:
            for log in st.session_state.logs[:10]:
                log_class = f"log-{log['type']}"
                st.markdown(f"""
                <div class="log-entry {log_class}">
                    <strong>[{log['time']}]</strong> {log['message']}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("🔇 No activity yet. Start by giving a voice command!")

# Features Section
st.markdown("---")
st.markdown("### ✨ Features")

feat_col1, feat_col2, feat_col3, feat_col4 = st.columns(4)

with feat_col1:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-icon">🎙️</div>
        <strong>Voice Control</strong>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Hands-free file management</p>
    </div>
    """, unsafe_allow_html=True)

with feat_col2:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-icon">📁</div>
        <strong>File Operations</strong>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Create, delete, and list files</p>
    </div>
    """, unsafe_allow_html=True)

with feat_col3:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-icon">🕐</div>
        <strong>System Info</strong>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Real-time date & time</p>
    </div>
    """, unsafe_allow_html=True)

with feat_col4:
    st.markdown("""
    <div class="feature-box">
        <div class="feature-icon">📊</div>
        <strong>Activity Tracking</strong>
        <p style="font-size: 0.9rem; margin-top: 0.5rem;">Monitor all operations</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; opacity: 0.7;">
    <p>🎙️ <strong>VoSys</strong> - Voice Operating System | Powered by Speech Recognition</p>
    <p style="font-size: 0.9rem;">Speak naturally and let VoSys handle the rest</p>
</div>
""", unsafe_allow_html=True)