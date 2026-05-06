from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import os

IMG = "/home/eduardo/Pictures/9de0133cdc41f941ec0c5f4aba52dbf1.jpg"
CACHE = os.path.expanduser("~/.cache/banner")
os.makedirs(CACHE, exist_ok=True)

RAMP = list("█▓▒░▪▫·  ")

def process(path, width):
    img = Image.open(path).convert("L")
    img = ImageEnhance.Sharpness(img).enhance(3.0)
    img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)

    ow, oh = img.size
    height = int(width * (oh / ow) * 0.48)
    img = img.resize((width, height), Image.LANCZOS)

    img = ImageEnhance.Contrast(img).enhance(6.0)
    img = ImageEnhance.Sharpness(img).enhance(2.0)
    for _ in range(3):
        img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)

    arr = np.array(img, dtype=np.float32)
    lo, hi = arr.min(), arr.max()
    if hi > lo:
        arr = (arr - lo) / (hi - lo) * 255.0
    return arr

# ANSI 256 greyscale ramp: 232 (dark) → 255 (bright white)
def to_ansi_grey(bv):
    return 232 + int(bv / 255 * 23)

SIZES = [55, 70, 90, 110, 130, 155]

for w in SIZES:
    print(f"Generating white woodcut width={w}…", flush=True)
    arr = process(IMG, w)
    n = len(RAMP) - 1
    out = f"{CACHE}/portrait_{w}.sh"
    with open(out, "w", encoding="utf-8") as f:
        for row in arr:
            parts = []
            prev_code = None
            for val in row:
                idx = max(0, min(n, int((255 - val) / 255.0 * n)))
                ch = RAMP[idx]
                code = to_ansi_grey(int(val))
                if code != prev_code:
                    parts.append(f"\\033[38;5;{code}m")
                    prev_code = code
                esc_ch = ch.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`")
                parts.append(esc_ch)
            parts.append("\\033[0m")
            f.write(f'    echo -e "{"".join(parts)}"\n')
    print(f"  Saved {out}")

print("All white banner sizes saved.")
