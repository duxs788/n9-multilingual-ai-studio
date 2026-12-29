# N8 Multilingual AI Studio

Local-first multilingual media transcription and subtitle review workspace.

**Status: v0.1 — early working prototype.** The core subtitle parser/exporter is tested. Local AI inference requires additional installation and a model download; full translation to arbitrary languages is planned, not implemented.

## Features
- Import audio/video and transcribe locally using faster-whisper (CPU or CUDA).
- Automatically detect the spoken language, or select a source language.
- Generate editable timestamped segments; review transcript alongside the media.
- Translate speech directly into English using multilingual Whisper models.
- Import SRT subtitles without an AI model.
- Export reviewed segments in SRT, TXT, CSV, and JSON.

## Quick start (Windows / Python 3.10–3.12)

Extract the entire ZIP, then double-click `ABRIR-N8.cmd`. The launcher creates a local virtual environment, installs dependencies if needed and opens the studio in your browser. Keep its console window open while using the app. The first installation requires internet access.

Manual alternative:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
For CUDA acceleration, install a compatible NVIDIA driver and the CUDA/cuDNN runtime required by your faster-whisper/CTranslate2 version. CPU mode is the default and does not require a GPU. First inference downloads the selected model from its distribution host.

## Tests
```powershell
python -m unittest discover -s tests -v
```

## Responsible use
Use only recordings you have permission to process. Follow the customer's instructions and confidentiality obligations; do not upload private task material to external services or use AI in assessments where it is forbidden. Review every segment for translation and transcription accuracy. Do not use a model to misrepresent language proficiency.

## Roadmap
- Local translation to multiple target languages.
- Confidence indicators, terminology glossary and comparison view.
- Batch processing and a project library.
- Desktop packaging and release documentation.

This repository is a portfolio prototype, not a claim of production deployment.
