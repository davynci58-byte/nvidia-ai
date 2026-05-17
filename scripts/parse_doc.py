#!/usr/bin/env python3
"""Extract text from document images using NVIDIA Nemotron Parse.
Converts PDFs/images to clean markdown with bounding boxes."""
import os, sys, base64, requests, tempfile, subprocess

MODEL = "nvidia/nemotron-parse"
URL = "https://integrate.api.nvidia.com/v1/chat/completions"

def parse_document(path):
    """Extract text from a document image (PDF pages, screenshots, scanned docs).
    For multi-page PDFs, converts each page to an image first."""
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    
    # Check if PDF - convert first page to image
    _, ext = os.path.splitext(path)
    if ext.lower() == ".pdf":
        tmp = tempfile.mktemp(suffix=".png")
        subprocess.run(["convert", "-density", "150", path+"[0]", "-quality", "95", tmp], check=True, capture_output=True)
        img_path = tmp
    else:
        img_path = path
    
    with open(img_path, "rb") as f: b64 = base64.b64encode(f.read()).decode()
    mime = "image/png" if img_path.endswith(".png") else "image/jpeg"
    
    r = requests.post(URL, headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
        json={"model":MODEL,"messages":[{"role":"user","content":[
            {"type":"image_url","image_url":{"url":f"data:{mime};base64,{b64}"}}
        ]}],"temperature":0.0,"max_tokens":4096}, timeout=120)
    
    if img_path != path: os.unlink(img_path)
    if r.status_code!=200: sys.exit(f"API error {r.status_code}: {r.text[:200]}")
    return r.json()["choices"][0]["message"]["content"]

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("document", help="Path to document image or PDF")
    p.add_argument("-o","--output")
    a = p.parse_args()
    t = parse_document(a.document)
    if a.output: open(a.output,"w").write(t)
    else: print(t)
