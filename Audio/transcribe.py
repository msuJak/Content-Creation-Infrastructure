#!/usr/bin/env python3
"""
تحويل الصوت لنص + ملف سبتايتل SRT باستخدام faster-whisper (مجاني وأوفلاين).

https://github.com/SYSTRAN/faster-whisper

الاستخدام:
    python transcribe.py --audio voice_clean.wav --out subs.srt
    python transcribe.py --audio voice_clean.wav --model small --language ar

الموديلات: tiny / base / small / medium / large-v3  (أكبر = أدق وأبطأ)
"""

import argparse
from pathlib import Path

from faster_whisper import WhisperModel


def srt_time(seconds: float) -> str:
    """يحوّل الثواني لصيغة SRT: 00:01:23,456"""
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    whole = int(secs)
    millis = int(round((secs - whole) * 1000))
    return f"{int(hours):02d}:{int(minutes):02d}:{whole:02d},{millis:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="تفريغ صوتي + SRT")
    parser.add_argument("--audio", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument("--out", default="subs.srt", help="ملف SRT الناتج")
    parser.add_argument("--model", default="small", help="حجم موديل Whisper")
    parser.add_argument("--language", default="ar", help="لغة الكلام")
    parser.add_argument("--max-chars", type=int, default=42,
                        help="أقصى عدد حروف في سطر السبتايتل")
    args = parser.parse_args()

    print(f"بيحمّل موديل {args.model} ... (أول مرة بينزّل الموديل)")
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    segments, info = model.transcribe(
        args.audio, language=args.language, vad_filter=True, beam_size=5
    )

    lines = []
    counter = 0
    for segment in segments:
        text = segment.text.strip()
        if not text:
            continue
        # لو السطر طويل، نقسمه على أقرب مسافة
        chunks = []
        while len(text) > args.max_chars:
            cut = text.rfind(" ", 0, args.max_chars)
            cut = cut if cut > 0 else args.max_chars
            chunks.append(text[:cut].strip())
            text = text[cut:].strip()
        if text:
            chunks.append(text)

        span = (segment.end - segment.start) / max(len(chunks), 1)
        for offset, chunk in enumerate(chunks):
            counter += 1
            start = segment.start + offset * span
            end = start + span
            lines.append(f"{counter}\n{srt_time(start)} --> {srt_time(end)}\n{chunk}\n")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"تم: {out_path}  |  {len(lines)} سطر سبتايتل")
    print(f"لغة الكلام المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")


if __name__ == "__main__":
    main()
