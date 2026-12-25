from pathlib import Path
from yt_dlp import YoutubeDL

url = input("Paste YouTube video URL: ").strip()

folder = Path.home() / "Downloads" / "YouTube"
folder.mkdir(parents=True, exist_ok=True)

options = {
    "format": "bv[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]/b",
    "merge_output_format": "mp4",
    "outtmpl": str(folder / "%(title)s [%(id)s].%(ext)s"),
    "noplaylist": True,
    "retries": 10,
}

with YoutubeDL(options) as ydl:
    ydl.download([url])

print(f"\nSaved in: {folder}")