# NVIDIA AI Toolkit — OpenClaw Skill

**All your NVIDIA NIM AI tools in one place.** One API key, seven capabilities.

### 🎤 Speech
- **Nemotron ASR** — Audio → Text (English)
- **Magpie TTS** — Text → Speech (9 languages, 5 voices)

### 🖼️ Vision & Documents
- **Nemotron Nano VL** — Image analysis and description
- **Nemotron Parse** — Extract text from PDFs, invoices, documents

### 🔒 Security
- **Gliner PII** — Detect and redact emails, phones, personal info

### 🔍 Search & Embeddings
- **NV-Embed QA** — 1024-dim text embeddings for RAG/semantic search

### 🌍 Translation
- **Riva Translate** — Text translation across 12 languages

## Quick Start

```bash
export NVIDIA_API_KEY=nvapi-...
pip install nvidia-riva-client requests

# Transcribe audio
python3 scripts/transcribe.py voice.ogg

# Analyze an image
python3 scripts/analyze_image.py photo.jpg "Describe this"

# Detect PII
python3 scripts/detect_pii.py "email@example.com" --redact

# Translate
python3 scripts/translate.py "Bonjour" --to English
```

Get a free API key at [build.nvidia.com](https://build.nvidia.com)
