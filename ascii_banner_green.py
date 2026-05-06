from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
import os

IMG = "/home/eduardo/Pictures/9de0133cdc41f941ec0c5f4aba52dbf1.jpg"
CACHE = os.path.expanduser("~/.cache/banner")
os.makedirs(CACHE, exist_ok=True)

RAMP = list("█▓▒░▪▫·  ")

def green_tint(bv):
    g = min(255, int(bv * 1.1))
    r = max(0,   int(bv * 0.15))
    b = max(0,   int(bv * 0.20))
    return (r, g, b)

def brightness_to_ansi_green(bv):
    # Map brightness to ANSI 256 green ramp (22–46 = dark→bright green)
    idx = int(bv / 255 * 24)
    return 22 + idx  # 22=dark green, 46=bright green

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

SIZES = [55, 70, 90, 110, 130, 155]

for w in SIZES:
    print(f"Generating green woodcut width={w}…", flush=True)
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
                code = brightness_to_ansi_green(int(val))
                if code != prev_code:
                    parts.append(f"\\033[38;5;{code}m")
                    prev_code = code
                esc_ch = ch.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`")
                parts.append(esc_ch)
            parts.append("\\033[0m")
            f.write(f'    echo -e "{"".join(parts)}"\n')
    print(f"  Saved {out}")

print("All green banner sizes saved.")
