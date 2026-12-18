#!/usr/bin/env python3
"""
توليد سكريبت فيديو عربي كامل من فكرة، بموديل لغة محلي مجاني (Ollama).

ليه Ollama؟ لأنه بيشغّل الموديل على جهازك من غير أي اشتراك ولا مفتاح API.
https://github.com/ollama/ollama

التجهيز (مرة واحدة):
    ollama pull qwen2.5:7b

الاستخدام:
    python idea_to_script.py --topic "لغز سفينة ماري سيليست" --minutes 8 --out script.md

لو عايز أفكار بدل سكريبت:
    python idea_to_script.py --topic "قصص غامضة" --mode ideas
"""

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen2.5:7b"

# 140 كلمة في الدقيقة تقريبًا = سرعة تعليق صوتي عربي طبيعية
WORDS_PER_MINUTE = 140

PROMPTS = {
    "ideas": """أنت كاتب محتوى عربي محترف. اقترح 10 أفكار فيديو عن الموضوع التالي: «{topic}».
لكل فكرة: عنوان جذاب في سطر، وجملة واحدة تشرح الزاوية اللي هنتكلم منها.
ممنوع أي معلومة غير حقيقية. اكتب بالعربي المصري البسيط.""",
    "script": """أنت كاتب سكريبتات محترف لفيديوهات عربية.
اكتب سكريبت فيديو عن: «{topic}»
الطول المطلوب: حوالي {words} كلمة (يعني {minutes} دقايق تعليق صوتي).

الشكل المطلوب:
1. افتتاحية في 15 ثانية تشد المشاهد من أول جملة.
2. المتن: مقسّم لمشاهد، وكل مشهد مكتوب بصيغة التعليق الصوتي (اللي بيتقال فعلاً).
3. نهاية فيها خلاصة أو سؤال يخلي المشاهد يعلّق.

الشروط:
- عربي مصري بسيط وطبيعي، مفيش فصحى متكلفة.
- جمل قصيرة، مفيش حشو.
- ممنوع تأليف أحداث أو أرقام. لو مش متأكد من معلومة، اكتب مكانها [تحقق].
- اكتب المشاهد بترقيم واضح، وكل مشهد في سطر منفصل.""",
    "titles": """اقترح 15 عنوان (Thumbnail + Title) لفيديو عن: «{topic}».
العنوان يكون أقل من 60 حرف، فيه فضول من غير كذب، وبالعربي المصري.""",
}


def ask_ollama(prompt: str, model: str, timeout: int = 900) -> str:
    """يبعت الطلب لموديل Ollama المحلي ويرجع النص."""
    payload = json.dumps(
        {"model": model, "prompt": prompt, "stream": False}
    ).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as error:
        sys.exit(
            "مش قادر أوصل لـ Ollama على "
            f"{OLLAMA_URL}.\n"
            "شغّل Ollama الأول (ollama serve) واتأكد إن الموديل متحمّل:\n"
            f"    ollama pull {model}\n"
            f"التفاصيل: {error}"
        )
    return data.get("response", "").strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="سكريبت فيديو عربي بموديل محلي")
    parser.add_argument("--topic", required=True, help="موضوع الفيديو")
    parser.add_argument("--minutes", type=int, default=8, help="مدة الفيديو بالدقايق")
    parser.add_argument(
        "--mode",
        choices=["script", "ideas", "titles"],
        default="script",
        help="script = سكريبت كامل، ideas = أفكار، titles = عناوين",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL, help="اسم الموديل في Ollama")
    parser.add_argument("--out", help="ملف الناتج (افتراضي: script.md)")
    args = parser.parse_args()

    if args.mode == "script":
        prompt = PROMPTS["script"].format(
            topic=args.topic,
            words=args.minutes * WORDS_PER_MINUTE,
            minutes=args.minutes,
        )
    else:
        prompt = PROMPTS[args.mode].format(topic=args.topic)

    print(f"بيشتغل على الموديل {args.model} ... (أول مرة ممكن تاخد وقت)")
    text = ask_ollama(prompt, args.model)

    out_path = Path(args.out or ("script.md" if args.mode == "script" else f"{args.mode}.md"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(f"# {args.topic}\n\n{text}\n", encoding="utf-8")

    word_count = len(text.split())
    print(f"تم. اتكتب {word_count} كلمة في: {out_path}")
    if args.mode == "script":
        print(f"وقت التعليق الصوتي المتوقع: {word_count / WORDS_PER_MINUTE:.1f} دقيقة")


if __name__ == "__main__":
    main()
