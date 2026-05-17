---
name: nvidia-ai
description: Consolidated NVIDIA NIM AI toolkit — speech-to-text, text-to-speech, vision, PII detection, embeddings, translation, and document parsing. All via NVIDIA's free hosted NIM APIs on build.nvidia.com using a single nvapi- key.
---

# NVIDIA AI Toolkit

One skill, one API key, seven AI capabilities — all running on NVIDIA's free NIM platform.

## Setup

```bash
pip install nvidia-riva-client requests
export NVIDIA_API_KEY=nvapi-...
```

## Scripts

| Script | Model | Capability | API Type |
|---|---|---|---|
| `transcribe.py` | Nemotron ASR Streaming | Speech → Text (English) | gRPC (streaming) |
| `synthesize.py` | Magpie TTS Multilingual | Text → Speech (9 languages, 5 voices) | gRPC |
| `analyze_image.py` | Nemotron Nano VL 8B | Image analysis & description | OpenAI-compat |
| `detect_pii.py` | Gliner PII | PII detection & redaction | OpenAI-compat |
| `embed.py` | NV-Embed QA v5 | 1024-dim text embeddings | OpenAI-compat |
| `translate.py` | Riva Translate 4B | Text translation (12 languages) | OpenAI-compat |
| `parse_doc.py` | Nemotron Parse | Document text extraction (PDF/images) | OpenAI-compat |

### Quick examples

```bash
# Speech
python3 scripts/transcribe.py voice.ogg
python3 scripts/synthesize.py "Hello world" output.wav

# Vision
python3 scripts/analyze_image.py photo.jpg "What's in this image?"

# PII
python3 scripts/detect_pii.py "My email is user@example.com" --redact

# Embeddings
python3 scripts/embed.py "Your text here" -t passage

# Translation
python3 scripts/translate.py "Bonjour le monde" --to English

# Document parsing
python3 scripts/parse_doc.py scanned_invoice.pdf -o output.md
```

## Models Reference

See `references/models.md` for full model IDs, function IDs, and details.
