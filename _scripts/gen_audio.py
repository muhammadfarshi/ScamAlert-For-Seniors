import asyncio
import edge_tts
import os
import subprocess
import re
import imageio_ffmpeg
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
base_dir = r"C:\Users\VICTUS\Desktop\ScamAlert_Farsheen_Sana"
video_assets = os.path.join(base_dir, "_video_assets")
audio_dir = os.path.join(video_assets, "audio")
frames_dir = os.path.join(video_assets, "frames")
os.makedirs(audio_dir, exist_ok=True)
os.makedirs(frames_dir, exist_ok=True)

segments = [
    {
        "id": "seg1_farsheen",
        "voice": "en-IN-PrabhatNeural",
        "rate": "+22%",
        "speaker": "Muhammad Farsheen KV",
        "title": "Stage 1 & 2: Empathise & Define",
        "subtitle": "Our 68-year-old grandfather in Kozhikode almost typed his pension OTP after an SMS threatened his account.",
        "text": "Our 68-year-old grandfather in Kozhikode almost typed his pension OTP after an SMS threatened to block his account. Our interviews revealed: seniors panic not from greed, but from manufactured fear."
    },
    {
        "id": "seg2_farsheen",
        "voice": "en-IN-PrabhatNeural",
        "rate": "+22%",
        "speaker": "Muhammad Farsheen KV",
        "title": "Stage 4: Baseline Model Blindspot",
        "subtitle": "Baseline Naive Bayes scored 98.5% on benchmark data, but failed real Indian delivery & UPI scams.",
        "text": "We first built a standard Naive Bayes baseline. It scored 98.5% on benchmark data, but failed real Indian scams—missing a courier customs fee scam because older datasets have zero awareness of UPI."
    },
    {
        "id": "seg3_sana",
        "voice": "en-IN-NeerjaNeural",
        "rate": "+22%",
        "speaker": "Sana Fathima Sidheeque",
        "title": "Stage 3 & 4: Ideation & Version 2 Design",
        "subtitle": "We built a domain tokenizer that converts links, amounts, and codes into universal pattern tokens.",
        "text": "To solve this, we redesigned Version 2. We built a domain tokenizer that converts links, phone numbers, amounts, and codes into pattern tokens, and trained it with real Indian local scams."
    },
    {
        "id": "seg4_sana",
        "voice": "en-IN-NeerjaNeural",
        "rate": "+22%",
        "speaker": "Sana Fathima Sidheeque",
        "title": "Stage 5: Live Demonstration",
        "subtitle": "Pasting an urgent electricity cutoff SMS: Scam Alert flags it immediately with 99.8% confidence!",
        "text": "Watch this: when we paste an urgent electricity disconnection scam, Scam Alert immediately flags it as dangerous with 99.8% confidence!"
    },
    {
        "id": "seg5_sana",
        "voice": "en-IN-NeerjaNeural",
        "rate": "+22%",
        "speaker": "Sana Fathima Sidheeque",
        "title": "Stage 5: Senior Warning UI & Impact",
        "subtitle": "Instead of technical jargon, seniors see a bold red STOP sign, Malayalam guidance, & 'Pause & Call Family'.",
        "text": "Instead of technical jargon, seniors see a bold red STOP sign, guidance in English and Malayalam, and a calming prompt: Pause and call your family. Scam Alert catches 100% of local scams!"
    }
]

async def gen_audio():
    total_dur = 0
    for s in segments:
        mp3 = os.path.join(audio_dir, f"{s['id']}.mp3")
        comm = edge_tts.Communicate(s['text'], s['voice'], rate=s['rate'])
        await comm.save(mp3)
        cmd = [ffmpeg_exe, "-i", mp3]
        res = subprocess.run(cmd, stderr=subprocess.PIPE, text=True, errors="ignore")
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", res.stderr)
        dur = int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3)) if m else 10.0
        s["duration"] = dur
        s["mp3"] = mp3
        total_dur += dur
        print(f"{s['id']}: {dur:.2f}s")
    print(f"Total Audio Duration: {total_dur:.2f}s")
    return total_dur

asyncio.run(gen_audio())
