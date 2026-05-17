#!/usr/bin/env python3
"""Transcribe audio using NVIDIA Nemotron ASR Streaming."""
import os, sys, subprocess, tempfile, wave
import riva.client

FID, RATE = "bb0837de-8c7b-481f-9ec8-ef5663e9c1fa", 16000

def transcribe(path):
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    auth = riva.client.Auth(uri="grpc.nvcf.nvidia.com:443", use_ssl=True,
        metadata_args=[["function-id",FID],["authorization",f"Bearer {key}"]])
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg","-y","-i",path,"-ar",str(RATE),"-ac","1","-sample_fmt","s16","-loglevel","error",tmp],check=True)
    with wave.open(tmp,"rb") as w: raw = w.readframes(w.getnframes())
    os.unlink(tmp)
    raw += b'\x00\x00'*int(RATE*0.5)
    cfg = riva.client.RecognitionConfig(encoding=riva.client.AudioEncoding.LINEAR_PCM,
        sample_rate_hertz=RATE, language_code="en-US", max_alternatives=1, enable_automatic_punctuation=True)
    sc = riva.client.StreamingRecognitionConfig(config=cfg, interim_results=False)
    svc = riva.client.ASRService(auth)
    out = []
    for r in svc.streaming_response_generator([raw[i:i+5120] for i in range(0,len(raw),5120)], sc):
        for rs in r.results:
            if rs.is_final:
                for a in rs.alternatives:
                    t = a.transcript.strip()
                    if t: out.append(t)
    return " ".join(out)

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("audio"); p.add_argument("-o","--output")
    a = p.parse_args()
    t = transcribe(a.audio)
    if a.output: open(a.output,"w").write(t+"\n")
    else: print(t)
