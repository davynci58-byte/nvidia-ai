#!/usr/bin/env python3
"""Synthesize speech using NVIDIA Magpie TTS Multilingual."""
import os, sys, wave
import riva.client
from riva.client.proto.riva_audio_pb2 import AudioEncoding

FID = "877104f7-e885-42b9-8de8-f6e4c6303969"
VOICES = ["Magpie-Multilingual.EN-US.Sofia","Magpie-Multilingual.EN-US.Aria",
          "Magpie-Multilingual.EN-US.Jason","Magpie-Multilingual.EN-US.Leo",
          "Magpie-Multilingual.EN-US.JohnVanStan"]
LANGS = {"en-US","es-ES","de-DE","fr-FR","vi-VN","it-IT","zh-CN","hi-IN","ja-JP"}

def synthesize(text, output, voice="Magpie-Multilingual.EN-US.Sofia", lang="en-US", sr=22050):
    key = os.environ.get("NVIDIA_API_KEY") or sys.exit("Set NVIDIA_API_KEY")
    auth = riva.client.Auth(uri="grpc.nvcf.nvidia.com:443", use_ssl=True,
        metadata_args=[["function-id",FID],["authorization",f"Bearer {key}"]])
    svc = riva.client.SpeechSynthesisService(auth)
    resp = svc.synthesize(text, voice, lang, sample_rate_hz=sr, encoding=AudioEncoding.LINEAR_PCM)
    with wave.open(output, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframesraw(resp.audio)
    print(f"Saved to {output}")

if __name__=="__main__":
    p = __import__("argparse").ArgumentParser()
    p.add_argument("text"); p.add_argument("output"); p.add_argument("-v","--voice", default=VOICES[0])
    p.add_argument("-l","--language", default="en-US"); p.add_argument("--sample-rate", type=int, default=22050)
    a = p.parse_args()
    synthesize(a.text, a.output, a.voice, a.language, a.sample_rate)
