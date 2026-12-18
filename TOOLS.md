# الأدوات: قائمة موثّقة ومتحقق منها

كل أداة هنا اتأكدنا من وجودها على GitHub ومن رخصتها بتاريخ **18 ديسمبر 2026**.
العمود "آخر تحديث" هو تاريخ آخر دفعة كود في المستودع وقت التحقق.

## Scripts — الأفكار والبحث وكتابة السكريبت

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | اللينك |
|---|---|---|---|---|
| Ollama | تشغيل موديلات لغة مفتوحة على جهازك بأمر واحد (أساس كل الكتابة المجانية) | MIT | 2026-12-18 | https://github.com/ollama/ollama |
| llama.cpp | نفس الفكرة بس أخف وأسرع على المعالج، بيشتغل على أي جهاز | MIT | 2026-12-18 | https://github.com/ggml-org/llama.cpp |
| Transformers | مكتبة Hugging Face: تحميل وتشغيل آلاف الموديلات المفتوحة | Apache-2.0 | 2026-12-18 | https://github.com/huggingface/transformers |
| LibreTranslate | ترجمة أوفلاين مجانية (عربي ↔ إنجليزي) للبحث وللترجمة | AGPL-3.0 | 2026-12-14 | https://github.com/LibreTranslate/LibreTranslate |

## Audio — الصوت والتعليق الصوتي والتفريغ

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | اللينك |
|---|---|---|---|---|
| edge-tts | تعليق صوتي عربي بجودة عالية بأصوات مايكروسوفت المجانية (أسهل وأسرع حل) | LGPL-3.0 | 2026-12-17 | https://github.com/rany2/edge-tts |
| Piper | تعليق صوتي أوفلاين على جهازك من غير إنترنت | GPL-3.0 | 2026-12-18 | https://github.com/OHF-Voice/piper1-gpl |
| Kokoro | موديل TTS خفيف وسريع بجودة عالية | Apache-2.0 | 2025-08-06 | https://github.com/hexgrad/kokoro |
| F5-TTS | استنساخ صوت من عينة قصيرة (نسخة صوتك) | MIT | 2026-12-18 | https://github.com/SWivid/F5-TTS |
| Whisper (OpenAI) | تحويل الكلام لنص، أقوى موديل مفتوح | MIT | 2026-08-31 | https://github.com/openai/whisper |
| faster-whisper | نفس Whisper بس أسرع 4 مرات وبياخد رام أقل (المستخدم في السكريبتات) | MIT | 2026-12-17 | https://github.com/SYSTRAN/faster-whisper |
| whisper.cpp | Whisper بلغة C++ بيشتغل على أي جهاز من غير بايثون | MIT | 2026-12-11 | https://github.com/ggml-org/whisper.cpp |
| WhisperX | تفريغ بتوقيت لكل كلمة (أفضل حاجة للسبتايتل) | BSD-2-Clause | 2026-11-21 | https://github.com/m-bain/whisperX |
| DeepFilterNet | إزالة ضوضاء وصدى من التسجيل | MIT / Apache-2.0 | 2026-11-06 | https://github.com/Rikorose/DeepFilterNet |
| Audacity | تحرير صوت يدوي (مجاني ومفتوح المصدر) | GPL-2.0+ | 2026-12-18 | https://github.com/audacity/audacity |

## Visuals — الصور والخلفيات

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | اللينك |
|---|---|---|---|---|
| ComfyUI | توليد صور بنظام العُقد، أشهر وأقوى واجهة مجانية | GPL-3.0 | 2026-12-18 | https://github.com/Comfy-Org/ComfyUI |
| diffusers | مكتبة Hugging Face لتوليد الصور بالكود (المستخدمة في السكريبت) | Apache-2.0 | 2026-12-18 | https://github.com/huggingface/diffusers |
| Stable Diffusion WebUI | واجهة ويب سهلة لتوليد الصور | AGPL-3.0 | 2026-03-02 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| InvokeAI | واجهة توليد صور احترافية بتنظيم مشاريع | Apache-2.0 | 2026-12-18 | https://github.com/invoke-ai/InvokeAI |
| rembg | إزالة خلفية الصور بأمر واحد (المستخدم في السكريبت) | MIT | 2026-12-17 | https://github.com/danielgatis/rembg |
| backgroundremover | إزالة خلفية الصور والفيديو | MIT | 2026-07-10 | https://github.com/nadermx/backgroundremover |
| Upscayl | تكبير الصور من غير ما تخسر الجودة | AGPL-3.0 | 2026-12-18 | https://github.com/upscayl/upscayl |

## Video_Automation — المونتاج والسبتايتل والتجميع

| الأداة | بتعمل إيه | الرخصة | آخر تحديث | اللينك |
|---|---|---|---|---|
| FFmpeg | الأداة الأم: قص، دمج، ضغط، سبتايتل، صوت — كل حاجة | LGPL-2.1+ / GPL-2.0+ | 2026-12-18 | https://github.com/FFmpeg/FFmpeg |
| MoviePy | مونتاج بالكود (بايثون): مشاهد، نصوص، مؤثرات | MIT | 2026-08-26 | https://github.com/Zulko/moviepy |
| MoneyPrinterTurbo | يعمل فيديو شورتس كامل من موضوع واحد | MIT | 2026-12-17 | https://github.com/harry0703/MoneyPrinterTurbo |
| pyVideoTrans | ترجمة ودبلجة وسبتايتل تلقائي للفيديو | GPL-3.0 | 2026-12-18 | https://github.com/jianchang512/pyvideotrans |
| auto-editor | يشيل السكتات والصمت تلقائيًا ويقص الفيديو | Unlicense | 2026-12-18 | https://github.com/WyattBlue/auto-editor |
| SubtitleEdit | تحرير وضبط السبتايتل بدقة | MIT | 2026-12-18 | https://github.com/SubtitleEdit/subtitleedit |
| Shotcut | مونتاج يدوي مجاني (لما تحتاج تلمس بإيدك) | GPL-3.0 | 2026-12-17 | https://github.com/mltframework/shotcut |

## أدوات اتشالت من القائمة (مش مستمرة أو رخصتها مش واضحة)

- `coqui-ai/TTS` — الشركة قفلت، آخر تحديث أغسطس 2024.
- `rhasspy/piper` — المستودع القديم متوقف (أرشيف)؛ البديل الشغال: `OHF-Voice/piper1-gpl`.
- `Anjok07/ultimatevocalremovergui` — مفيش ملف رخصة واضح في المستودع.
- `xinntao/Real-ESRGAN` — آخر تحديث أغسطس 2024؛ البديل الشغال: `upscayl/upscayl`.
