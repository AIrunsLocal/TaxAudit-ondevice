# Sample Audio Files for Voice Input Demo

## Overview

Sample 90-second audio files for demonstrating the voice input feature in Field Notebook.
Each file contains ambient room noise to simulate actual field recordings.

| File | Duration | Demo Transcription |
|------|----------|-------------------|
| `inventory_observation.wav` | 90s | Warehouse/inventory audit observation |
| `cfo_meeting_notes.wav` | 90s | CFO meeting discussion |
| `procurement_walkthrough.wav` | 90s | Procurement control walkthrough |
| `fixed_asset_review.wav` | 90s | Fixed asset documentation review |

## Quick Demo Instructions

1. **Live Microphone Recording** (Recommended for Demo)
   - Click the microphone button in the Field Notebook tab
   - Speak your field observation (e.g., "Observed inventory discrepancy in warehouse section B")
   - The browser's Web Speech API instantly transcribes your speech
   - Transcription appears in the text area for review/editing

2. **Audio File Upload**
   - Click "Choose File" in the Voice Input section
   - Select any .wav, .mp3, or .m4a audio file
   - The demo provides realistic audit-related transcriptions
   - For production, integrate with Whisper or faster-whisper

## Demo Talking Points

- **On-Device Processing**: Voice transcription happens entirely on the device
- **Privacy First**: No audio data sent to external services
- **Field-Ready**: Works offline in secure client environments
- **Time Savings**: Faster than typing detailed observations
- **Compliance**: Audio can be retained locally for documentation

## Creating Test Audio Files

To create actual test audio files for the demo:

```bash
# Using Python with gTTS (text-to-speech)
pip install gTTS
python -c "from gtts import gTTS; gTTS('Observed control deficiency in accounts receivable', lang='en').save('test_observation.mp3')"

# Or record using Windows Voice Recorder
# Start Menu > Voice Recorder > Record your observation
```

## Supported Audio Formats

- WAV (recommended)
- MP3
- M4A
- WebM (browser recording)
- OGG

## Production Integration Notes

For actual speech-to-text in production:

1. **faster-whisper** (Recommended for on-device):
   ```bash
   pip install faster-whisper
   ```

2. **OpenAI Whisper**:
   ```bash
   pip install openai-whisper
   ```

3. **Windows Speech Recognition** (COM-based):
   - Uses Windows built-in speech engine
   - No additional dependencies
