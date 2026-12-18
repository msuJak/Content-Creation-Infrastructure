#!/usr/bin/env python3
"""
مثال MoviePy 2.x: مونتاج بالكود لما تحتاج تحكم في كل مشهد.

https://github.com/Zulko/moviepy

ليه MoviePy؟ لأنك تقدر تحدد لكل صورة مدتها، وتضيف حركة (zoom)، وتكتب نص في مكان معين،
وترتّب المشاهد بالكود. FFmpeg أسرع، لكن MoviePy أوضح لما الشغل معقّد.

الاستخدام:
  python moviepy_example.py --images images/ --audio voice.wav --out final.mp4
"""

import argparse
from pathlib import Path

from moviepy import AudioFileClip, ImageClip, concatenate_videoclips

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def main() -> None:
    parser = argparse.ArgumentParser(description="مونتاج بسيط بـ MoviePy")
    parser.add_argument("--images", required=True)
    parser.add_argument("--audio", required=True)
    parser.add_argument("--out", default="final_moviepy.mp4")
    parser.add_argument("--size", default="1080x1920")
    args = parser.parse_args()

    width, height = (int(value) for value in args.size.lower().split("x"))

    image_dir = Path(args.images)
    images = [p for p in sorted(image_dir.iterdir()) if p.suffix.lower() in IMAGE_EXTENSIONS]
    if not images:
        raise SystemExit(f"مفيش صور في {image_dir}")

    audio = AudioFileClip(args.audio)
    per_image = audio.duration / len(images)

    clips = []
    for path in images:
        clip = (
            ImageClip(str(path))
            .with_duration(per_image)
            .resized(height=height)
            .with_position("center")
        )
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose").with_audio(audio)
    video.write_videofile(
        args.out, fps=30, codec="libx264", audio_codec="aac",
        temp_audiofile="temp-audio.m4a", remove_temp=True,
    )
    print(f"تم: {args.out}")


if __name__ == "__main__":
    main()
