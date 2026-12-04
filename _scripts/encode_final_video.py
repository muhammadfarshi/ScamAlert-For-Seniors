import os
import subprocess
import imageio_ffmpeg
import shutil

ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
base_dir = r"C:\Users\VICTUS\Desktop\ScamAlert_Farsheen_Sana"
video_assets = os.path.join(base_dir, "_video_assets")
frames_dir = os.path.join(video_assets, "frames")
audio_dir = os.path.join(video_assets, "audio")
parts_dir = os.path.join(video_assets, "parts")
final_dir = os.path.join(base_dir, "05_Final")
final_mp4 = os.path.join(final_dir, "ScamAlert_Farsheen_Sana_Demo.mp4")

os.makedirs(parts_dir, exist_ok=True)
os.makedirs(final_dir, exist_ok=True)

part_files = []
for i in range(1, 6):
    img = os.path.join(frames_dir, f"scene{i}.png")
    aud = os.path.join(audio_dir, f"seg{i}_farsheen.mp3" if i <= 2 else f"seg{i}_sana.mp3")
    part = os.path.join(parts_dir, f"part{i}.mp4")

    cmd = [
        ffmpeg_exe,
        "-y",
        "-loop", "1",
        "-i", img,
        "-i", aud,
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-pix_fmt", "yuv420p",
        "-shortest",
        part
    ]
    subprocess.run(cmd, check=True)
    print(f"Encoded Part {i}: {part}")
    part_files.append(part)

concat_txt = os.path.join(parts_dir, "concat.txt")
with open(concat_txt, "w", encoding="utf-8") as f:
    for p in part_files:
        escaped_p = p.replace('\\', '/')
        f.write(f"file '{escaped_p}'\n")

print("\nConcatenating parts into final video...")
temp_out = os.path.join(video_assets, "final_assembled.mp4")
cmd_concat = [
    ffmpeg_exe,
    "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", concat_txt,
    "-c", "copy",
    temp_out
]
subprocess.run(cmd_concat, check=True)

# Move to final location
shutil.copy2(temp_out, final_mp4)
print(f"\nSUCCESS! Demo video created at: {final_mp4}")
print(f"File size: {os.path.getsize(final_mp4)} bytes")

# Check video duration
cmd_check = [ffmpeg_exe, "-i", final_mp4]
res = subprocess.run(cmd_check, capture_output=True, text=True, errors="ignore")
import re
m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", res.stderr)
if m:
    print(f"Video Duration: {m.group(1)}:{m.group(2)}:{m.group(3)}")
