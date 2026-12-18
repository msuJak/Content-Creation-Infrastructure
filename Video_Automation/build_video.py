#!/usr/bin/env python3
"""
تجميع فيديو نهائي من صور + تعليق صوتي + سبتايتل، بـ FFmpeg.

https://github.com/FFmpeg/FFmpeg

بيعمل إيه:
  1. يوزّع مدة الصوت على الصور بالتساوي.
  2. يظبط المقاس (افتراضي 1080×1920 رأسية).
  3. يحرق السبتايتل على الفيديو (لو فيه ملف srt).
  4. يطلع mp4 جاهز للنشر.

الاستخدام:
  python build_video.py --images images/ --audio voice_clean.wav --srt subs.srt --out final.mp4
  python build_video.py --images images/ --audio voice.wav --out final.mp4 --size 1920x1080
"""

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def require_ffmpeg() -> None:
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            raise SystemExit(
                f"{tool} مش متثبت. لينكس: sudo apt install ffmpeg  |  ويندوز: https://ffmpeg.org"
            )


def audio_duration(path: Path) -> float:
    command = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "json", str(path),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return float(json.loads(result.stdout)["format"]["duration"])


def main() -> None:
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("--images", required=True, help="مجلد الصور")
    parser.add_argument("--audio", required=True, help="ملف التعليق الصوتي")
    parser.add_argument("--srt", help="ملف السبتايتل (اختياري)")
    parser.add_argument("--out", default="final.mp4")
    parser.add_argument("--size", default="1080x1920", help="المقاس، مثال 1080x1920")
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--font", default="Noto Naskh Arabic",
                        help="خط السبتايتل (لازم يكون متثبت على الجهاز)")
    args = parser.parse_args()

    require_ffmpeg()

    image_dir = Path(args.images)
    images = [p for p in sorted(image_dir.iterdir()) if p.suffix.lower() in IMAGE_EXTENSIONS]
    if not images:
        raise SystemExit(f"مفيش صور في {image_dir}")

    duration = audio_duration(Path(args.audio))
    per_image = duration / len(images)
    width, height = args.size.lower().split("x")

    with tempfile.TemporaryDirectory() as temp_dir:
        list_file = Path(temp_dir) / "images.txt"
        lines = []
        for image in images:
            lines.append(f"file '{image.resolve()}'")
            lines.append(f"duration {per_image:.3f}")
        # آخر صورة لازم تتكرر عشان concat يقبلها
        lines.append(f"file '{images[-1].resolve()}'")
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

        video_filters = (
            f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1"
        )
        if args.srt:
            srt_path = str(Path(args.srt).resolve()).replace(":", r"\:")
            video_filters += (
                f",subtitles='{srt_path}':force_style="
                f"'FontName={args.font},FontSize=20,PrimaryColour=&H00FFFFFF,"
                f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=80'"
            )

        command = [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", str(list_file),
            "-i", args.audio,
            "-vf", video_filters,
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-pix_fmt", "yuv420p", "-r", str(args.fps),
            "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart",
            args.out,
        ]
        print("بيجمّع الفيديو ...")
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0:
            raise SystemExit(f"FFmpeg فشل:\n{result.stderr[-2000:]}")

    print(f"تم: {args.out}  |  المدة {duration:.1f} ثانية  |  {len(images)} صورة")


if __name__ == "__main__":
    main()
