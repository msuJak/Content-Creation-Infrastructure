#!/usr/bin/env python3
"""
تنظيف الصوت وتوحيد مستواه بـ FFmpeg (مجاني وأوفلاين).

https://github.com/FFmpeg/FFmpeg

اللي بيعمله:
  1. بيقص الترددات الواطية (دوشة المروحة والتكييف).
  2. بيشيل ضوضاء الخلفية (afftdn).
  3. بيوحّد مستوى الصوت لمعيار النشر (loudnorm: -16 LUFS).

الاستخدام:
    python clean_audio.py --input voice.mp3 --out voice_clean.wav

لو التسجيل فيه ضوضاء جامدة (تسجيل موبايل في شارع مثلًا)، شغّل DeepFilterNet الأول:
    https://github.com/Rikorose/DeepFilterNet
    deepFilter voice.wav -o cleaned/
"""

import argparse
import shutil
import subprocess
from pathlib import Path


def require_ffmpeg() -> None:
    if shutil.which("ffmpeg") is None:
        raise SystemExit(
            "FFmpeg مش متثبت.\n"
            "لينكس: sudo apt install ffmpeg   |   ويندوز: نزّله من https://ffmpeg.org وحطه في PATH"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="تنظيف وتوحيد الصوت")
    parser.add_argument("--input", required=True, help="ملف الصوت الأصلي")
    parser.add_argument("--out", default="voice_clean.wav", help="ملف الناتج")
    parser.add_argument("--denoise", default="-25", help="قوة إزالة الضوضاء (nf)")
    args = parser.parse_args()

    require_ffmpeg()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    filters = (
        "highpass=f=80,"                                   # قص الواطي
        f"afftdn=nf={args.denoise},"                       # إزالة ضوضاء
        "loudnorm=I=-16:TP=-1.5:LRA=11"                    # توحيد المستوى
    )

    command = [
        "ffmpeg", "-y", "-i", args.input,
        "-af", filters,
        "-ar", "48000", "-ac", "1",
        str(out_path),
    ]
    print(" ".join(command))
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        raise SystemExit(f"FFmpeg فشل:\n{result.stderr[-1500:]}")

    print(f"تم: {out_path}")


if __name__ == "__main__":
    main()
