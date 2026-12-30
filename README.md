# Voice Assistant

A simple Python voice assistant that listens through the microphone, understands speech and talks back.

- Records 5 seconds of audio with `sounddevice`
- Converts speech to text with `SpeechRecognition` (Google Web Speech)
- Replies out loud with `pyttsx3` text-to-speech
- Handles commands such as telling the time and opening websites

## Setup

```bash
pip install -r requirements.txt
python voice_assistant.py
```

Speak after the "Say something" prompt.

**Author:** Jainil Jogi, Robotics & Autonomous Systems, Arizona State University · [Portfolio](https://jainil23.netlify.app/)
