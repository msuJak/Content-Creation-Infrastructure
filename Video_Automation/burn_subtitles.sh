#!/usr/bin/env bash
# حرق السبتايتل على فيديو موجود بـ FFmpeg.
# الاستخدام: ./burn_subtitles.sh input.mp4 subs.srt output.mp4 "Noto Naskh Arabic"

set -euo pipefail

INPUT="${1:?input video required}"
SRT="${2:?srt file required}"
OUTPUT="${3:-output.mp4}"
FONT="${4:-Noto Naskh Arabic}"

ffmpeg -y -i "$INPUT" \
  -vf "subtitles='${SRT}':force_style='FontName=${FONT},FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=80'" \
  -c:v libx264 -crf 20 -preset medium -c:a copy \
  "$OUTPUT"

echo "تم: $OUTPUT"
