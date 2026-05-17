#!/usr/bin/env python3
"""Analyze images using NVIDIA Nemotron Nano VL (vision-language model)."""
import os, sys, base64, requests

MODEL = "nvidia/llama-3.1-nemotron-nano-vl-8b-v1"
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def analyze(path, prompt="Describe this image in detail"):
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    with open(path, "rb") as f: b64 = base64.b64encode(f.read()).decode()
    ext = os.path.splitext(path)[1].lower()
    mime = {"jpg":"image/jpeg","jpeg":"image/jpeg","png":"image/png","webp":"image/webp"}.get(ext,"image/jpeg")
    r = requests.post(URL, headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
        json={"model":MODEL,"messages":[{"role":"user","content":[
            {"type":"text","text":prompt},
            {"type":"image_url","image_url":{"url":f"data:{mime};base64,{b64}"}}
        ]}],"max_tokens":1024}, timeout=60)
    if r.status_code!=200: sys.exit(f"API error {r.status_code}: {r.text[:200]}")
    return r.json()["choices"][0]["message"]["content"]

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("image"); p.add_argument("prompt", nargs="?", default="Describe this image in detail")
    p.add_argument("-o","--output")
    a = p.parse_args()
    t = analyze(a.image, a.prompt)
    if a.output: open(a.output,"w").write(t+"\n")
    else: print(t)
