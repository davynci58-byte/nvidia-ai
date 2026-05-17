# NVIDIA AI Models Reference

## Speech-to-Text
| Model | ID | Function ID | Method |
|---|---|---|---|
| Nemotron ASR Streaming | — | `bb0837de-8c7b-481f-9ec8-ef5663e9c1fa` | gRPC streaming |

## Text-to-Speech
| Model | ID | Function ID | Method |
|---|---|---|---|
| Magpie TTS Multilingual | — | `877104f7-e885-42b9-8de8-f6e4c6303969` | gRPC |

## Vision & Multimodal
| Model | Endpoint | Notes |
|---|---|---|
| `nvidia/llama-3.1-nemotron-nano-vl-8b-v1` | chat/completions | Image analysis, fast |
| `nvidia/nemotron-nano-12b-v2-vl` | chat/completions | Larger, more detailed |

## PII Detection
| Model | Endpoint | Notes |
|---|---|---|
| `nvidia/gliner-pii` | chat/completions | Detects email, phone, person, etc. |

## Embeddings
| Model | Endpoint | Dims |
|---|---|---|
| `nvidia/nv-embedqa-e5-v5` | /v1/embeddings | 1024 |

## Translation
| Model | Endpoint | Languages |
|---|---|---|
| `nvidia/riva-translate-4b-instruct-v1.1` | chat/completions | 12 languages |

## Document Parsing
| Model | Endpoint | Notes |
|---|---|---|
| `nvidia/nemotron-parse` | chat/completions | Vision-based, PDF/image input |

## TTS Voices (Magpie Multilingual)
- `Magpie-Multilingual.EN-US.Sofia` (Female)
- `Magpie-Multilingual.EN-US.Aria` (Female)
- `Magpie-Multilingual.EN-US.Jason` (Male)
- `Magpie-Multilingual.EN-US.Leo` (Male)
- `Magpie-Multilingual.EN-US.JohnVanStan` (Male)

### Languages
en-US, es-ES, de-DE, fr-FR, vi-VN, it-IT, zh-CN, hi-IN, ja-JP
