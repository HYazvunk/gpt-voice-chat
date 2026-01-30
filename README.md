# GPT Voice Chat

A simple voice-based chatbot that lets you have conversations with GPT using your microphone. Speak your question, and get AI-powered responses.

## Features

- 🎙️ Voice input via microphone
- 🔊 Speech-to-text using OpenAI Whisper
- 🤖 AI responses powered by GPT-3.5 Turbo
- 🛡️ Basic content filtering
- 📝 Conversation logging

## Requirements

- Python 3.8+
- OpenAI API key
- Working microphone

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/gpt-voice-chat.git
cd gpt-voice-chat
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

Run the script:
```bash
python gpt_voice_chat.py
```

The program will:
1. Record 5 seconds of audio from your microphone
2. Transcribe the audio to text
3. Send the text to GPT and display the response

Say "çık" (exit) to stop the program.

## Configuration

You can modify these settings in the script:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `RECORDING_DURATION` | 5 | Recording length in seconds |
| `SAMPLE_RATE` | 44100 | Audio sample rate |

## Project Structure

```
gpt-voice-chat/
├── gpt_voice_chat.py    # Main script
├── requirements.txt     # Dependencies
├── .env                 # API keys (not tracked)
├── .gitignore
├── logs/                # Conversation logs
└── README.md
```

## License

MIT License
