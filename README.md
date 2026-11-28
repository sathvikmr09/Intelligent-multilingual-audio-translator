# LinguaVoice AI — Intelligent Multilingual Audio Translation System

A Python application that converts recorded speech into text, translates it with Google Gemini, and synthesizes the translated speech. Built with Streamlit and a modular processing pipeline.

## Features
- Browser microphone recording, WAV/AIFF/FLAC uploads and text input
- 13 selectable source and target languages, including Kannada and Hindi
- Google speech recognition through SpeechRecognition
- Gemini translation via the Google Gen AI SDK
- gTTS audio playback and MP3/text downloads
- Session-local results and configurable model

## Architecture
```mermaid
flowchart LR
 A[Microphone or audio upload] --> B[Speech recognition]
 B --> C[Gemini translation]
 T[Typed text] --> C
 C --> D[gTTS synthesis]
 D --> E[Playback and download]
```

## Quick start (Python 3.11 recommended)
```bash
python -m venv .venv
```
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1` (or use `.venv\Scripts\python.exe` directly). On macOS/Linux: `source .venv/bin/activate`.
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open http://localhost:8501. Obtain a key at https://aistudio.google.com/apikey and enter it in the sidebar, or copy `.env.example` to `.env` and fill in the key. Choose a Gemini model available to your account if the default is unavailable. Never commit `.env`.

## Example
Select English → Kannada, record “Good morning, how are you?”, then click Translate. The app displays the recognized text and translated text and generates playable audio. You can also type the sentence to bypass speech recognition. Same-language conversion does not require Gemini credentials.

## Structure
- `app.py`: Streamlit UI and session handling
- `pipeline.py`: speech recognition, translation and synthesis functions
- `tests/test_pipeline.py`: offline unit tests
- `.env.example`: configuration template

## Tests
```bash
python -m unittest discover -s tests -v
```
The tests cover validation, language configuration and mocked pipeline orchestration. They do not establish translation accuracy or live service availability.

## Limitations and privacy
This is interactive record-then-translate, not continuous streaming or simultaneous interpretation. Internet access is required for speech recognition, Gemini and gTTS. Provider quotas, model availability and language quality vary. Audio is sent to Google's speech recognition service; text is sent to Gemini and gTTS. Do not submit confidential data. Use short, clear recordings; microphone permission is required. Live API calls and browser UI need verification with your own environment and credentials. No accuracy or latency benchmarks are claimed.
