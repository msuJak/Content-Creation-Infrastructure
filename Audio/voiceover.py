#!/usr/bin/env python3
"""
تعليق صوتي عربي مجاني بـ edge-tts (أصوات مايكروسوفت، بدون مفتاح ولا اشتراك).

https://github.com/rany2/edge-tts

الاستخدام:
    python voiceover.py --text-file script.md --voice ar-EG-ShakirNeural --out voice.mp3
    python voiceover.py --text "جملة قصيرة" --out test.mp3

لو عايز تشوف كل الأصوات العربية المتاحة:
    edge-tts --list-voices | grep ar-
"""

import argparse
import asyncio
import re
from pathlib import Path

import edge_tts

# أصوات عربية مجانية (أسماء edge-tts الرسمية)
VOICES = {
    "ar-EG-SalmaNeural": "أنثى - مصري",
    "ar-EG-ShakirNeural": "رجل - مصري",
    "ar-SA-ZariyahNeural": "أنثى - سعودي",
    "ar-SA-HamedNeural": "رجل - سعودي",
    "ar-AE-FatimaNeural": "أنثى - إماراتي",
    "ar-AE-HamdanNeural": "رجل - إماراتي",
}


def clean_script(text: str) -> str:
    """يشيل علامات الماركداون والعناوين قبل ما تتحول لصوت."""
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.MULTILINE)   # عناوين
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)                  # بولد
    text = re.sub(r"^\s*[-*]\s+", "", text, flags=re.MULTILINE)    # نقط
    text = re.sub(r"\[(تحقق|ملاحظة|موسيقى)[^\]]*\]", "", text)     # ملاحظات إخراج
    return re.sub(r"\n{3,}", "\n\n", text).strip()


async def synthesize(text: str, voice: str, rate: str, out_path: Path) -> None:
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    await communicate.save(str(out_path))


def main() -> None:
    parser = argparse.ArgumentParser(description="تعليق صوتي عربي مجاني")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--text", help="النص مباشرة")
    source.add_argument("--text-file", help="ملف نصي أو ماركداون")
    parser.add_argument("--voice", default="ar-EG-ShakirNeural",
                        help="اسم الصوت (شوف القائمة في أول الملف)")
    parser.add_argument("--rate", default="+0%", help="سرعة الكلام، مثال: -10%% أو +10%%")
    parser.add_argument("--out", default="voice.mp3", help="ملف الصوت الناتج")
    args = parser.parse_args()

    if args.text_file:
        raw = Path(args.text_file).read_text(encoding="utf-8")
    else:
        raw = args.text
    text = clean_script(raw)

    if len(text) < 20:
        raise SystemExit("النص قصير جدًا أو فاضي بعد التنظيف.")

    out_path = Path(args.out)
    asyncio.run(synthesize(text, args.voice, args.rate, out_path))

    print(f"تم: {out_path}  |  الصوت: {VOICES.get(args.voice, args.voice)}")
    print(f"عدد الحروف: {len(text)}")


if __name__ == "__main__":
    main()
