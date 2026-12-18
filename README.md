# البنية التحتية لصناعة المحتوى

مستودع واحد فيه كل الأدوات المجانية والمفتوحة المصدر اللي بنستخدمها في صناعة المحتوى:
من الفكرة → السكريبت → الصوت → الصورة → الفيديو النهائي، ومعاها قوالب تشغيل جاهزة.

## المبدأ

- **أدوات مجانية ومفتوحة المصدر فقط** (MIT / Apache-2.0 / GPL وما شابه). مفيش أي أداة مدفوعة أو اشتراك.
- **مفيش أي مفتاح أو كلمة سر أو بيانات خاصة** جوه المستودع. لو احتجنا مفتاح لأي خدمة، بيتحط في ملف `.env` محلي وGit بيتجاهله (شوف `.gitignore`).
- كل أداة مكتوبة هنا **موجودة فعلاً على GitHub واتأكدنا منها** بتاريخ 18 ديسمبر 2026: اللينك شغال، الرخصة مذكورة، وآخر تحديث للكود قريب.

## المجلدات

| المجلد | بيعمل إيه |
|---|---|
| `Scripts/` | توليد الأفكار وكتابة السكريبت بموديل لغة محلي (Ollama) |
| `Audio/` | التعليق الصوتي (TTS)، تنظيف الصوت، تحويل الصوت لنص (Whisper) |
| `Visuals/` | توليد الصور، إزالة الخلفية، تكبير الصور |
| `Video_Automation/` | المونتاج البرمجي، السبتايتل، تجميع الفيديو النهائي (FFmpeg + MoviePy) |
| `Workflows/` | قوالب التشغيل الجاهزة: خط الإنتاج كامل من الفكرة للفيديو |

## خط الإنتاج: إزاي الأدوات بتشتغل مع بعض

1. **الفكرة والسكريبت** — `Ollama` + موديل مفتوح (زي `qwen2.5` أو `llama3.1`) يكتبلك سكريبت عربي.
   السكريبت الجاهز: `Scripts/idea_to_script.py`.
2. **التعليق الصوتي** — `edge-tts` (مجاني، أصوات عربية كويسة) أو `Piper` (أوفلاين على جهازك).
   السكريبت الجاهز: `Audio/voiceover.py`.
3. **تنظيف الصوت** — FFmpeg (`loudnorm` + `afftdn`) لتوحيد الصوت وإزالة الدوشة، و`DeepFilterNet` لو التسجيل فيه ضوضاء جامدة.
   السكريبت الجاهز: `Audio/clean_audio.py`.
4. **التفريغ والسبتايتل** — `faster-whisper` (أو `WhisperX` لو عايز توقيت لكل كلمة) يطلعلك ملف `.srt`.
   السكريبت الجاهز: `Audio/transcribe.py`.
5. **الصور** — `ComfyUI` أو `diffusers` لتوليد الصور، و`rembg` لإزالة الخلفية.
   السكريبت الجاهز: `Visuals/make_visuals.py`.
6. **تجميع الفيديو** — FFmpeg يجمع الصور + الصوت + السبتايتل في mp4، و`MoviePy` لو عايز تحكم في كل مشهد.
   السكريبتات: `Video_Automation/build_video.py` و`Video_Automation/moviepy_example.py`.
7. **لمسات أخيرة** — `auto-editor` يشيل السكتات، و`MoneyPrinterTurbo` يعمل نسخة شورتس، و`SubtitleEdit` لضبط الترجمة يدويًا.

## التثبيت (مرة واحدة)

```bash
# 1) الأدوات الأساسية
sudo apt install ffmpeg python3 python3-pip      # على ويندوز: نزّل FFmpeg من ffmpeg.org وحطه في PATH

# 2) مكتبات بايثون اللي بنستخدمها
pip install -r requirements.txt

# 3) موديل محلي للكتابة (مجاني بالكامل، بيشتغل على جهازك)
#    نزّل Ollama من: https://github.com/ollama/ollama
ollama pull qwen2.5:7b
```

## أول تجربة سريعة (5 دقايق)

```bash
# 1) سكريبت من فكرة
python Scripts/idea_to_script.py --topic "لغز سفينة ماري سيليست" --minutes 8 --out script.md

# 2) صوت من السكريبت
python Audio/voiceover.py --text-file script.md --voice ar-EG-ShakirNeural --out voice.mp3

# 3) تنظيف الصوت
python Audio/clean_audio.py --input voice.mp3 --out voice_clean.wav

# 4) سبتايتل
python Audio/transcribe.py --audio voice_clean.wav --out subs.srt

# 5) فيديو نهائي من مجلد صور
python Video_Automation/build_video.py --images images/ --audio voice_clean.wav --srt subs.srt --out final.mp4
```

كل التفاصيل والشرح خطوة بخطوة في `Workflows/01_full_pipeline.md`.

## قواعد التشغيل

- **مجاني بس**: مفيش أي أداة أو API مدفوع في المستودع.
- **ترشيد**: شغّل الموديل المحلي مرة واحدة، وخزّن النواتج في مجلد `output/` بدل ما تعيد التوليد.
- **أمان**: مفيش مفاتيح في أي ملف عام. `.env` دايمًا في `.gitignore`.

## قائمة الأدوات الكاملة

شوف `TOOLS.md` — فيه كل أداة، رخصتها، ولينك المستودع، وآخر تحديث.
