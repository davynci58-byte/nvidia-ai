#!/usr/bin/env python3
"""Detect PII (emails, phones, etc.) using NVIDIA Gliner PII."""
import os, sys, json, requests

MODEL = "nvidia/gliner-pii"
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def scan(text, labels=None):
    """Scan text for PII. Returns list of detected entities."""
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    prompt = text
    if labels:
        prompt = f"Find these PII types: {', '.join(labels)} in: {text}"
    r = requests.post(URL, headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
        json={"model":MODEL,"messages":[{"role":"user","content":prompt}],"max_tokens":1024}, timeout=30)
    if r.status_code!=200: sys.exit(f"API error {r.status_code}: {r.text[:200]}")
    return r.json()

def scan_and_redact(text):
    """Scan text for PII and return redacted version."""
    result = scan(text)
    entities = result.get("entities", [])
    if not entities:
        return text, []
    tagged = result.get("tagged_text", text)
    return tagged, entities

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("text", help="Text to scan for PII")
    p.add_argument("--labels", help="Comma-separated PII types (email,phone,person,etc)")
    p.add_argument("--redact", action="store_true", help="Show redacted version")
    a = p.parse_args()
    if a.redact:
        tagged, ents = scan_and_redact(a.text)
        print("=== Redacted ===")
        print(tagged)
        print(f"\n=== Found {len(ents)} entities ===")
        for e in ents: print(f"  {e['label']}: {e['text']} (score: {e.get('score','?')})")
    else:
        result = scan(a.text, a.labels.split(",") if a.labels else None)
        ents = result.get("entities", [])
        print(f"Found {len(ents)} entities:")
        for e in ents: print(f"  {e['label']}: {e['text']} (score: {e.get('score','?')})")
