#!/usr/bin/env python3
"""
صور الفيديو: إزالة الخلفية + (اختياري) توليد صور بالكود.

الأدوات:
  - rembg  (MIT)          إزالة خلفية الصور: https://github.com/danielgatis/rembg
  - diffusers (Apache-2.0) توليد صور: https://github.com/huggingface/diffusers

الاستخدام:
  # إزالة خلفية كل الصور في مجلد
  python make_visuals.py remove-bg --input images_raw/ --out images/

  # توليد صور من وصف نصي (محتاج مكتبات diffusers + رام كبيرة)
  python make_visuals.py generate --prompt "شارع قديم في الغردقة وقت الغروب، أسلوب سينمائي" --count 4 --out images/

ملاحظة: توليد الصور محتاج جهاز قوي. لو جهازك ضعيف، استخدم ComfyUI على جهاز فيه GPU،
أو ولّد الصور من أي واجهة مجانية ونزّلها في مجلد images/.
"""

import argparse
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def remove_background(input_dir: Path, out_dir: Path) -> None:
    try:
        from rembg import remove
    except ImportError:
        raise SystemExit("مكتبة rembg مش متثبتة. شغّل: pip install rembg")

    from PIL import Image

    out_dir.mkdir(parents=True, exist_ok=True)
    files = [p for p in sorted(input_dir.iterdir()) if p.suffix.lower() in IMAGE_EXTENSIONS]
    if not files:
        raise SystemExit(f"مفيش صور في {input_dir}")

    for path in files:
        with Image.open(path) as image:
            result = remove(image)
            target = out_dir / f"{path.stem}.png"
            result.save(target)
        print(f"تم: {target}")


def generate_images(prompt: str, count: int, out_dir: Path, model_id: str) -> None:
    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        raise SystemExit(
            "توليد الصور محتاج: pip install diffusers accelerate torch\n"
            "ولو مفيش GPU، الأفضل تستخدم ComfyUI أو واجهة مجانية على النت."
        )

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"بيحمّل الموديل {model_id} على {device} ...")

    pipe = AutoPipelineForText2Image.from_pretrained(model_id, torch_dtype=dtype)
    pipe = pipe.to(device)

    out_dir.mkdir(parents=True, exist_ok=True)
    for index in range(count):
        image = pipe(prompt=prompt, num_inference_steps=4, guidance_scale=0.0).images[0]
        target = out_dir / f"generated_{index + 1:02d}.png"
        image.save(target)
        print(f"تم: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description="أدوات الصور")
    sub = parser.add_subparsers(dest="command", required=True)

    p_bg = sub.add_parser("remove-bg", help="إزالة خلفية الصور")
    p_bg.add_argument("--input", required=True)
    p_bg.add_argument("--out", required=True)

    p_gen = sub.add_parser("generate", help="توليد صور من وصف نصي")
    p_gen.add_argument("--prompt", required=True)
    p_gen.add_argument("--count", type=int, default=1)
    p_gen.add_argument("--out", required=True)
    p_gen.add_argument("--model", default="black-forest-labs/FLUX.1-schnell",
                       help="موديل مفتوح (FLUX.1-schnell رخصته Apache-2.0)")

    args = parser.parse_args()
    if args.command == "remove-bg":
        remove_background(Path(args.input), Path(args.out))
    else:
        generate_images(args.prompt, args.count, Path(args.out), args.model)


if __name__ == "__main__":
    main()
