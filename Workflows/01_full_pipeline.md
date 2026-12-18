# قالب التشغيل الكامل: من فكرة إلى فيديو

ده القالب اللي بنمشي عليه في أي فيديو جديد. الخطوات بالترتيب، وكل خطوة ليها أمر جاهز.

## قبل ما تبدأ

```bash
pip install -r requirements.txt
sudo apt install ffmpeg          # لو مش متثبت
ollama pull qwen2.5:7b           # موديل الكتابة المحلي
```

## الخطوة 1: الفكرة والسكريبت

```bash
python Scripts/idea_to_script.py --topic "الموضوع بتاعك" --minutes 8 --out output/script.md
```

- عايز أفكار الأول؟ `--mode ideas`
- عايز عناوين؟ `--mode titles`

**قاعدة إلزامية:** أي رقم أو تاريخ أو اسم في السكريبت، راجعه من مصدر قبل التسجيل. الكلمة `[تحقق]` معناها إن الموديل مش متأكد.

## الخطوة 2: التعليق الصوتي

```bash
python Audio/voiceover.py --text-file output/script.md --voice ar-EG-ShakirNeural --out output/voice.mp3
```

أصوات تانية: `ar-EG-SalmaNeural` (أنثى مصرية)، `ar-SA-HamedNeural` (رجل سعودي).
شوف كل الأصوات: `edge-tts --list-voices | grep ar-`

عايز صوت أوفلاين؟ `Piper` — https://github.com/OHF-Voice/piper1-gpl

## الخطوة 3: تنظيف الصوت

```bash
python Audio/clean_audio.py --input output/voice.mp3 --out output/voice_clean.wav
```

تسجيل فيه ضوضاء جامدة؟ شغّل DeepFilterNet الأول:
https://github.com/Rikorose/DeepFilterNet

## الخطوة 4: السبتايتل

```bash
python Audio/transcribe.py --audio output/voice_clean.wav --out output/subs.srt
```

دقة أعلى (أبطأ): `--model medium`
توقيت لكل كلمة: WhisperX — https://github.com/m-bain/whisperX

## الخطوة 5: الصور

```bash
# لو عندك صور جاهزة وعايز تشيل خلفيتها
python Visuals/make_visuals.py remove-bg --input output/images_raw/ --out output/images/

# أو ولّد صور (محتاج جهاز قوي)
python Visuals/make_visuals.py generate --prompt "وصف المشهد" --count 6 --out output/images/
```

بدائل: ComfyUI (الأقوى) — https://github.com/Comfy-Org/ComfyUI

## الخطوة 6: التجميع

```bash
python Video_Automation/build_video.py \
  --images output/images/ \
  --audio output/voice_clean.wav \
  --srt output/subs.srt \
  --out output/final.mp4
```

عايز تحكم في كل مشهد بالكود؟ `python Video_Automation/moviepy_example.py ...`

## الخطوة 7: لمسات أخيرة

```bash
# شيل السكتات الطويلة
auto-editor output/final.mp4 --margin 0.2sec

# نسخة شورتس كاملة من موضوع واحد
# MoneyPrinterTurbo: https://github.com/harry0703/MoneyPrinterTurbo

# ضبط السبتايتل يدويًا لو محتاج
# SubtitleEdit: https://github.com/SubtitleEdit/subtitleedit
```

## أوامر التنفيذ السريع

كل الخطوات اللي فوق في أمر واحد:

```bash
bash Workflows/pipeline.sh "الموضوع بتاعك" 8 ar-EG-ShakirNeural
```

## تشيك ليست قبل النشر

- [ ] كل معلومة في السكريبت متأكد منها من مصدر
- [ ] الصوت متوحّد المستوى (مش عالي في مكان وواطي في مكان)
- [ ] السبتايتل مظبوط إملائيًا وواضح على الموبايل
- [ ] المقاس صح للمنصة (1080×1920 لتيك توك وريلز، 1920×1080 ليوتيوب)
- [ ] مفيش مفاتيح أو بيانات خاصة في أي ملف هيتنشر
