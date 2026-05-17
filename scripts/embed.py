#!/usr/bin/env python3
"""Generate embeddings using NVIDIA NV-Embed QA."""
import os, sys, json, requests

MODEL = "nvidia/nv-embedqa-e5-v5"
URL = "https://integrate.api.nvidia.com/v1/embeddings"

def embed(text, input_type="passage"):
    """Generate embedding vector for text. Use 'query' for search queries, 'passage' for documents."""
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    r = requests.post(URL, headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"},
        json={"model":MODEL,"input":text,"input_type":input_type}, timeout=30)
    if r.status_code!=200: sys.exit(f"API error {r.status_code}: {r.text[:200]}")
    return r.json()["data"][0]["embedding"]

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("text"); p.add_argument("-t","--type", choices=["query","passage"], default="passage")
    p.add_argument("-o","--output")
    a = p.parse_args()
    vec = embed(a.text, a.type)
    s = json.dumps(vec)
    if a.output: open(a.output,"w").write(s)
    else: print(f"1024-dim embedding [{s[:100]}...]")
