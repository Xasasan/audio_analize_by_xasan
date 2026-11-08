# audio_analize_by_xasan

Call audio analysis prototype (2025): **who spoke, what they said, and how they felt.**

```
test_audio.wav → resample to 16 kHz → pyannote speaker diarization
              → speech-to-text for each speaker turn (Google Speech Recognition)
              → sentiment for each turn (Hugging Face pipeline)
```

Output, one block per speaker turn:
```
Time: 0.5 - 4.2
Speaker: SPEAKER_00
Transcription: ...
Sentiment: [{'label': 'POSITIVE', 'score': 0.98}]
```

## Run
```bash
pip install -r requirements.txt
python main.py
```
`pyannote/speaker-diarization` is a gated model: accept its terms on Hugging Face and put your token in `use_auth_token` in `main.py`.

This was my first diarization project. The production version I built later (fine-tuned NVIDIA Sortformer for Uzbek call-center audio) is described on my profile.
