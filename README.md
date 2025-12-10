# Vania AI — Bilingual Voice Agent (Python)

![Vania AI Banner](https://img.shields.io/badge/Vania%20AI-Bilingual%20Voice%20Intelligence-f43f5e?style=for-the-badge&logo=openai) 
[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Twilio](https://img.shields.io/badge/Twilio-Voice%20API-F22F46?style=flat-square&logo=twilio)](https://www.twilio.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-Realtime%20API-412991?style=flat-square&logo=openai)](https://openai.com/)

**Vania AI** is a state-of-the-art outbound phone agent designed to conduct seamless, natural conversations in both **English** and **Tamil**. Built on a custom **LongGraph** engine, it utilizes **Twilio Media Streams** for low-latency audio transmission and **OpenAI's Realtime API** for human-like speech-to-speech interaction.

---

## 🚀 Features

- **Bilingual Intelligence**: Automatically detects if a user speaks Tamil or English and switches context instantly.
- **Realtime Latency**: Powered by OpenAI's Realtime API for sub-second responses.
- **Graph-Based Control**: Visual conversation flow management using LongGraph nodes.
- **Interruptibility**: Handles user interruptions gracefully.
- **Premium UI**: Clean, corporate dashboard for initiating and monitoring calls.

---

## 🏗️ Architecture

The system bridges standard telephony (Twilio) with modern generative AI (OpenAI Realtime) via a high-performance Python FastAPI server.

```mermaid
graph TD
    User((User Phone)) <-->|PSTN/VoIP| Twilio[Twilio Cloud]
    Twilio <-->|WebSocket Media Stream| Server[FastAPI Server]
    
    subgraph "Vania AI Core"
        Server <-->|Audio Stream| Realtime[OpenAI Realtime API]
        Server -- Events --> Graph[LongGraph Engine]
        Graph -- State API --> Nodes[Agent Nodes]
    end
    
    subgraph "Agent Nodes"
        N1[Call Start]
        N2[Detect Language]
        N3[Pitch Product]
        N4[Capture Interest]
        N5[End Call]
    end
    
    Nodes --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    
    UI[Web Dashboard] -- REST API --> Server
```

---

## 🔄 Conversation Flow

 The agent follows a deterministic state machine while allowing for dynamic natural language generation within each state.

```mermaid
stateDiagram-v2
    [*] --> CallStart: Dial Out
    
    CallStart --> DetectLanguage: Intro & Ask Time
    
    state DetectLanguage {
        [*] --> Listen
        Listen --> Analyze: "Enna solreenga?" / "Yes go ahead"
        Analyze --> Tamil: Tamil Detected
        Analyze --> English: English Detected
    }
    
    Tamil --> PitchProduct: "வணக்கம்..."
    English --> PitchProduct: "Great..."
    
    PitchProduct --> CaptureInterest: Explain Health Plan
    
    state CaptureInterest {
        [*] --> CheckResponse
        CheckResponse --> Interested: "Yes/Interested"
        CheckResponse --> NotInterested: "No/Busy"
        CheckResponse --> Rephrase: Unclear
        Rephrase --> CheckResponse
    }
    
    Interested --> EndCall: Record Lead
    NotInterested --> EndCall: Polite Exit
    
    EndCall --> [*]: Hangup
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.9+
- Twilio Account (SID, Auth Token, Phone Number)
- OpenAI API Key (with Realtime API access)
- Ngrok (for local development tunneling)

### 1. Clone & Install
```bash
git clone https://github.com/your-username/vania-ai.git
cd vania-ai
pip install -r requirements.txt
```

### 2. Configure Environment
Copy the example environment file:
```bash
cp .env.example .env
```
Edit `.env` with your credentials:
```ini
OPENAI_API_KEY=sk-...
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
TWILIO_PHONE_NUMBER=+1234567890
DOMAIN=https://your-ngrok-url.app
```

### 3. Run the Server
```bash
python -m server.main
```
Server will start at `http://localhost:3000`.

### 4. Expose via Ngrok
To receive audio streams from Twilio, your localhost must be accessible:
```bash
ngrok http 3000
```
Update `DOMAIN` in `.env` with your new ngrok URL.

---

## 🖥️ Usage

1. **Dashboard**: Open [http://localhost:3000](http://localhost:3000).
2. **Make a Call**: Enter a destination phone number and click **"Start Conversation"**.
3. **Logs**: Watch real-time logs in the dashboard as the agent navigates the graph.

---

## 📂 Project Structure

```
vania-ai/
├── agent/                  # Core Agent Logic
│   ├── nodes/              # Individual State Nodes
│   │   ├── call_start.py
│   │   ├── detect_language.py
│   │   └── ...
│   ├── graph.py            # LongGraph Definition
│   └── metaprompt.md       # System Prompts
├── server/                 # Backend Infrastructure
│   ├── main.py             # FastAPI App & Routes
│   ├── realtime_session.py # OpenAI socket wrapper
│   └── twilio_stream.py    # Media handler
├── static/                 # Frontend Assets
│   ├── index.html
│   └── styles.css
├── longgraph.py            # Graph Engine Class
└── requirements.txt
```

---

## 📜 License

MIT License. Free to use and modify.
