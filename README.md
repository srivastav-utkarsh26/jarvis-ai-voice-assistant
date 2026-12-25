# JARVIS AI Voice Assistant

A Python voice assistant that listens to spoken commands, answers questions using an AI model through OpenRouter, speaks the answers aloud, opens websites, searches Google, and tells the current time and date. It also has a text mode for typing commands instead of speaking.

Built by [Utkarsh Srivastav](https://github.com/srivastav-utkarsh26), B.Tech–M.Tech CSE (Cyber Security) student at UPSIFS, Lucknow.

## Features

- **Voice mode** — speak a command and JARVIS listens, processes it, and replies by voice
- **Text mode** — type commands when a microphone is not available
- **AI answers** — general questions are answered by an AI model via the OpenRouter API, with recent conversation history kept for context
- **Website shortcuts** — say "open YouTube", "open GitHub", "open Gmail" and more to launch sites in the browser
- **Google search** — say "search for cyber security basics" to open a Google search
- **Time and date** — ask "what time is it" or "what is today's date"
- **Optional wake word** — start with "Jarvis" or give the command directly
- **Friendly error handling** — clear spoken messages for API, network, microphone, and speech-recognition problems

## Tech Stack

- Python 3
- SpeechRecognition — speech-to-text (Google Web Speech API)
- pyttsx3 — offline text-to-speech
- OpenAI Python SDK — used to call the OpenRouter API
- PyAudio — microphone input

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/srivastav-utkarsh26/jarvis-ai-voice-assistant.git
   cd jarvis-ai-voice-assistant
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set your OpenRouter API key as an environment variable. Get a key from [OpenRouter](https://openrouter.ai/keys).

   Windows (PowerShell):

   ```powershell
   $env:OPENROUTER_API_KEY = "your-api-key-here"
   ```

   macOS / Linux:

   ```bash
   export OPENROUTER_API_KEY="your-api-key-here"
   ```

   > Never paste your API key directly into the code or commit it to GitHub. Always keep it in an environment variable.

## How to Run

```bash
python main.py
```

Then choose a mode:

- `1` — Voice mode
- `2` — Text mode
- `3` — Exit

## Example Commands

- "Jarvis, open YouTube"
- "Open GitHub"
- "Search for digital forensics basics"
- "What time is it?"
- "What is today's date?"
- "Explain what a firewall is"
- "Stop Jarvis" — exits voice mode

## Project Structure

```text
jarvis-ai-voice-assistant/
├── main.py            # Complete assistant: speech input/output, commands, AI answers
├── requirements.txt   # Python dependencies
├── .env.example       # Example environment variable setup
└── README.md
```

## Author

**Utkarsh Srivastav** — [github.com/srivastav-utkarsh26](https://github.com/srivastav-utkarsh26)

Interested in cyber security, digital forensics, artificial intelligence, and building practical projects in Python.
