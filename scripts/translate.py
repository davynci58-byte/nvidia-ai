#!/usr/bin/env python3
"""Translate text using NVIDIA Riva Translate (12 languages)."""
import os, sys, json, requests

MODEL = "nvidia/riva-translate-4b-instruct-v1.1"
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def translate(text, src="French", tgt="English"):
    """Translate between languages. Auto-detects source if not specified."""
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    r = requests.post(URL, headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
        json={"model":MODEL,"messages":[
            {"role":"system","content":f"Translate from {src} to {tgt}. Only output the translation."},
            {"role":"user","content":text}
        ],"max_tokens":512}, timeout=30)
    if r.status_code!=200: sys.exit(f"API error {r.status_code}: {r.text[:200]}")
    return r.json()["choices"][0]["message"]["content"].strip()

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("text"); p.add_argument("--from", dest="src", default="auto", help="Source language")
    p.add_argument("--to", dest="tgt", default="English", help="Target language")
    p.add_argument("-o","--output")
    a = p.parse_args()
    t = translate(a.text, a.src, a.tgt)
    if a.output: open(a.output,"w").write(t+"\n")
    else: print(t)
