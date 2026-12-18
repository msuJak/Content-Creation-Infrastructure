#!/usr/bin/env bash
# خط الإنتاج كامل من فكرة لفيديو: سكريبت → صوت → تنظيف → سبتايتل → تجميع.
#
# الاستخدام:
#   bash pipeline.sh "موضوع الفيديو" [الدقايق] [الصوت]
# مثال:
#   bash pipeline.sh "لغز سفينة ماري سيليست" 8 ar-EG-ShakirNeural

set -euo pipefail

TOPIC="${1:?اكتب موضوع الفيديو الأول}"
MINUTES="${2:-8}"
VOICE="${3:-ar-EG-ShakirNeural}"

# مكان السكريبتات: المجلد الأب لمجلد Workflows
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/output"
mkdir -p "$OUT/images_raw" "$OUT/images"

echo "== 1/5 سكريبت =="
python "$ROOT/Scripts/idea_to_script.py" --topic "$TOPIC" --minutes "$MINUTES" --out "$OUT/script.md"

echo "== 2/5 تعليق صوتي =="
python "$ROOT/Audio/voiceover.py" --text-file "$OUT/script.md" --voice "$VOICE" --out "$OUT/voice.mp3"

echo "== 3/5 تنظيف الصوت =="
python "$ROOT/Audio/clean_audio.py" --input "$OUT/voice.mp3" --out "$OUT/voice_clean.wav"

echo "== 4/5 سبتايتل =="
python "$ROOT/Audio/transcribe.py" --audio "$OUT/voice_clean.wav" --out "$OUT/subs.srt"

echo "== 5/5 تجميع =="
if [ -z "$(ls -A "$OUT/images" 2>/dev/null)" ]; then
  echo "مفيش صور في $OUT/images — حط صورك هناك الأول، وبعدين شغّل:"
  echo "  python \"$ROOT/Video_Automation/build_video.py\" --images \"$OUT/images\" --audio \"$OUT/voice_clean.wav\" --srt \"$OUT/subs.srt\" --out \"$OUT/final.mp4\""
  exit 0
fi

python "$ROOT/Video_Automation/build_video.py" \
  --images "$OUT/images" \
  --audio "$OUT/voice_clean.wav" \
  --srt "$OUT/subs.srt" \
  --out "$OUT/final.mp4"

echo "خلصنا. الفيديو: $OUT/final.mp4"
