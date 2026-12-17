import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def extract_audio(video_path: Path, output_path: Path | None, fmt: str) -> Path:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg not found in PATH. Install FFmpeg first.")
    if not video_path.exists():
        raise FileNotFoundError(f"Input file not found: {video_path}")

    out = output_path or video_path.with_suffix(f".{fmt}")

    cmd = ["ffmpeg", "-y", "-i", str(video_path), "-vn", "-ac", "1", "-ar", "16000"]
    if fmt == "mp3":
        cmd += ["-c:a", "libmp3lame", "-b:a", "64k"]
    elif fmt == "wav":
        cmd += ["-c:a", "pcm_s16le"]
    cmd.append(str(out))

    subprocess.run(cmd, check=True)
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract speech-ready audio from a video file.")
    parser.add_argument("video", type=Path, help="Path to input video (mp4, mkv, mov, etc.)")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Optional output audio path")
    parser.add_argument("-f", "--format", choices=["mp3", "wav"], default="mp3", help="Output format (default: mp3)")
    args = parser.parse_args()

    try:
        result = extract_audio(args.video, args.output, args.format)
        print(f"Saved audio to: {result}")
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()