"""Build a subtitled working cut from the audio stems and silent master."""
import argparse
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("project", choices=["three-bells", "a-trace-in-salt", "her-voice"])
folder = Path(__file__).resolve().parent / parser.parse_args().project / "edit"
tracks = sorted(folder.glob("*.wav"))
cmd = ["ffmpeg", "-n", "-i", "Picture.mp4"]
for track in tracks:
    cmd.extend(["-i", track.name])
mix = "".join(f"[{i}:a]" for i in range(1, len(tracks)+1))
mix += f"amix=inputs={len(tracks)}:normalize=0,loudnorm=I=-16:TP=-1.9:LRA=8[a]"
subprocess.run(cmd + ["-filter_complex", mix, "-map", "0:v", "-map", "[a]",
    "-vf", "ass=title.ass", "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-ar", "48000", "-movflags", "+faststart", "../working-cut.mp4"],
    cwd=folder, check=True)
