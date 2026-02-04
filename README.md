# 🤖 Jarvis - Voice Activated Virtual Assistant

A Python-based AI assistant that responds to the wake word "Jarvis" and performs tasks like web browsing, playing music, controlling your PC, fetching news, and answering questions using OpenAI GPT-4o.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

## ✨ Features

### 🎤 Voice Recognition
- Wake word detection ("Jarvis")
- Natural language command processing
- Google Speech Recognition

### 🧠 AI-Powered Responses
- **GPT-4o Integration** - Latest OpenAI model
- **Personality System** - British butler persona with wit
- **Learning System** - Adapts to your preferences over time
- **Conversation Memory** - Remembers context across interactions

### 🌐 Web & Media
- **Open ANY Website** - Just say the name
- **Play ANY Music** - Searches in Spotify desktop app
- **Launch ANY App** - 40+ Windows apps pre-configured
- **News Headlines** - Via NewsAPI

### 🖥️ PC System Controls
| Category | Commands |
|----------|----------|
| **Volume** | "volume up", "volume down", "mute", "louder" |
| **Brightness** | "brightness up", "brightness down", "dimmer" |
| **WiFi** | "wifi on", "wifi off", "turn on wifi" |
| **Bluetooth** | "bluetooth on", "bluetooth off" |
| **Power** | "shutdown", "restart", "sleep", "lock" |
| **Screen** | "screenshot", "screen off", "monitor off" |
| **System** | "battery status", "system info" |
| **Cleanup** | "empty recycle bin", "clear clipboard" |

## 📋 Prerequisites

- Python 3.8+
- Windows 10/11
- Working microphone
- Internet connection
- API Keys:
  - [OpenAI API Key](https://platform.openai.com/api-keys)
  - [NewsAPI Key](https://newsapi.org/register) (free)

## 🚀 Installation

### 1. Navigate to the project
```bash
cd "opous jarvis"
```

### 2. Create virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note**: If `pyaudio` fails, try: `pip install pipwin && pipwin install pyaudio`

### 4. Configure API Keys
```bash
copy .env.example .env
```
Edit `.env` and add your keys:
```
OPENAI_API_KEY=your_openai_key
NEWSAPI_KEY=your_newsapi_key
```

## 🎮 Usage

```bash
python jarvis.py
```

### Voice Commands

| Command | Action |
|---------|--------|
| "Jarvis" | Wake word - activates assistant |
| "Open YouTube" | Opens any website |
| "Play Shape of You" | Searches song in Spotify |
| "Launch VS Code" | Opens any application |
| "Volume up / down" | Controls volume |
| "Brightness up / down" | Controls brightness |
| "WiFi on / off" | Toggles WiFi |
| "Bluetooth on / off" | Toggles Bluetooth |
| "Lock" | Locks the PC |
| "Screenshot" | Takes a screenshot |
| "Battery status" | Reports battery level |
| "News" | Reads top headlines |
| "Thank you" | Positive feedback (helps learning) |
| Any question | Answered by GPT-4o |
| "Bye" | Exits Jarvis |

### Example Interaction
```
You: "Jarvis"
Jarvis: "At your service sir!"
You: "Volume up"
Jarvis: "Increasing volume sir"
```

## 📁 Project Structure

```
opous jarvis/
├── jarvis.py            # Main application
├── personality.py       # Personality & learning system
├── system_controls.py   # PC control functions
├── jarvis_memory.json   # Persistent memory storage
├── musicLibrary.py      # Music library (optional)
├── requirements.txt     # Python dependencies
├── .env.example         # Environment template
├── .env                 # Your API keys (create this)
└── README.md            # This file
```

## 🎭 Personality & Learning

Jarvis has a unique personality:
- **British Butler Style** - Sophisticated and respectful
- **Witty Responses** - Subtle dry humor
- **Addresses you as "Sir"** - Professional yet warm

**Learning Features:**
- Remembers conversation history
- Tracks your preferences
- Adapts greetings based on time and usage
- Learning from feedback ("thank you" = positive, "wrong" = negative)

## 🛠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Could not understand audio" | Speak clearly, reduce background noise |
| PyAudio installation fails | Use `pipwin install pyaudio` |
| API errors | Verify keys in `.env`, check internet |
| System controls not working | Run as Administrator |

## 📄 License

MIT License - Feel free to use and modify!

---

**Built with ❤️ by Azim**

*"At your service, sir!"* - Jarvis
This jarvis 2.0 is the new and upgarded version of the previous one i made its built with minimal code and is much more efficient and user friendly. You can run it easyly by bashing cd "opous jarvis"
pip install -r requirements.txt
copy .env.example .env   # Add your API keys
python jarvis.py
Thank you for reviewing it. Made with love by Azzi...