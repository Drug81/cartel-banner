from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import os

RAMP = list(
    "█▉▊▋▌▍▎▏▓▒░Ñ@B%8&#MWXoabkdhpqwmZO0QLCJUYXzcvunxrjft/\\|()"
    "1{}[]?-_+~<>i!lI;:,\"^`'. "
)

def brightness_to_ansi(bv):
    return 232 + int(bv / 255 * 23)

def process(path, visual_width):
    img = Image.open(path).convert("L")
    img = ImageEnhance.Contrast(img).enhance(3.2)
    img = ImageEnhance.Sharpness(img).enhance(7.0)
    img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)
    img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)
    img = ImageEnhance.Contrast(img).enhance(2.3)

    ow, oh = img.size
    height = int(visual_width * (oh / ow) * 0.47)
    img = img.resize((visual_width, height), Image.LANCZOS)

    arr = np.array(img, dtype=np.float32)
    lo, hi = arr.min(), arr.max()
    if hi > lo:
        arr = (arr - lo) / (hi - lo) * 255.0

    n = len(RAMP) - 1
    lines = []
    for row in arr:
        parts = []
        prev_code = None
        for val in row:
            idx = max(0, min(n, int((255 - val) / 255.0 * n)))
            ch = RAMP[idx]
            code = brightness_to_ansi(int(val))
            if code != prev_code:
                parts.append(f"\\033[38;5;{code}m")
                prev_code = code
            esc_ch = ch.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`")
            parts.append(esc_ch)
        parts.append("\\033[0m")
        lines.append("".join(parts))
    return lines

IMG = "/home/eduardo/Pictures/9de0133cdc41f941ec0c5f4aba52dbf1.jpg"
CACHE = os.path.expanduser("~/.cache/banner")
os.makedirs(CACHE, exist_ok=True)

# (visual_width, min_columns_to_use_this_size)
SIZES = [55, 70, 90, 110, 130, 155]

for w in SIZES:
    print(f"Generating width={w}...", flush=True)
    lines = process(IMG, w)
    out = f"{CACHE}/portrait_{w}.sh"
    with open(out, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(f'    echo -e "{line}"\n')
    print(f"  Saved {out} ({len(lines)} rows)")

print("All sizes generated.")
