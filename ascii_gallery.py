from PIL import Image, ImageEnhance, ImageFilter
import numpy as np
from scipy.ndimage import uniform_filter

IMG = "/home/eduardo/Pictures/9de0133cdc41f941ec0c5f4aba52dbf1.jpg"
WIDTH = 420

# ── Character ramps ─────────────────────────────────────────────────
RAMPS = {
    "full":     list("█▉▊▋▌▍▎▏▓▒░Ñ@B%8&#MWXoabkdhpqwmZO0QLCJUYzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "),
    "hatch":    list("▓▒░#XH+|/\\=:-. "),           # crosshatch / line art
    "dots":     list("@%#*+:·. "),                   # stipple / dot matrix
    "block":    list("█▓▒░▪▫·  "),                   # pure blocks
    "minimal":  list("@#=-:. "),                     # clean minimal
    "braille":  list("⣿⣷⣯⣟⡿⢿⣻⣽⣾⣹⣸⡸⢸⠸⠐⠀"),        # braille density
}

STYLES = [
    # (name, subtitle, ramp_key, contrast, sharpness, edge_passes, local_contrast, tint_fn, bg, font_size)
    (
        "1 — Engraving Classic",
        "Fine detail · warm silver tint · adaptive local contrast",
        "full", 3.5, 6.0, 2, True,
        lambda bv: (min(255,int(bv*1.03)), bv, max(0,int(bv*0.90))),
        "#000000", "4.2px",
    ),
    (
        "2 — Woodcut High Contrast",
        "Extreme contrast · near-binary · bold block fills",
        "block", 6.0, 2.0, 3, False,
        lambda bv: (bv, bv, bv),
        "#000000", "5px",
    ),
    (
        "3 — Sepia Engraving",
        "Rich sepia palette · medium contrast · full ramp",
        "full", 3.0, 5.0, 2, True,
        lambda bv: (min(255,int(bv*1.12)), min(255,int(bv*0.88)), max(0,int(bv*0.55))),
        "#0d0800", "4.2px",
    ),
    (
        "4 — Gothic Blue",
        "Cold blue-grey tones · high contrast · full ramp",
        "full", 3.8, 6.0, 2, True,
        lambda bv: (max(0,int(bv*0.70)), min(255,int(bv*0.85)), min(255,int(bv*1.10))),
        "#00000d", "4.2px",
    ),
    (
        "5 — Crosshatch Lines",
        "Line-art only characters · hatching ramp · high sharpness",
        "hatch", 4.5, 8.0, 4, True,
        lambda bv: (min(255,int(bv*1.05)), min(255,int(bv*1.05)), min(255,int(bv*0.85))),
        "#000000", "5px",
    ),
    (
        "6 — Stipple Dots",
        "Dot-matrix stipple · soft contrast · pure greyscale",
        "dots", 2.5, 3.0, 1, True,
        lambda bv: (bv, bv, bv),
        "#060606", "5px",
    ),
]

def load_and_process(path, width, contrast, sharpness, edge_passes, local_contrast):
    img = Image.open(path).convert("L")
    img = ImageEnhance.Sharpness(img).enhance(3.0)
    img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)

    ow, oh = img.size
    height = int(width * (oh / ow) * 0.48)
    img = img.resize((width, height), Image.LANCZOS)

    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Sharpness(img).enhance(sharpness)
    for _ in range(edge_passes):
        img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)

    arr = np.array(img, dtype=np.float32)

    if local_contrast:
        blurred = uniform_filter(arr, size=max(3, width // 50))
        arr = arr - blurred * 0.30
        arr = np.clip(arr, 0, 255)

    lo, hi = arr.min(), arr.max()
    if hi > lo:
        arr = (arr - lo) / (hi - lo) * 255.0
    return arr

def arr_to_html(arr, ramp_key, tint_fn):
    ramp = RAMPS[ramp_key]
    n = len(ramp) - 1
    rows = []
    for row in arr:
        parts = []
        for val in row:
            idx = max(0, min(n, int((255 - val) / 255.0 * n)))
            ch = ramp[idx]
            r, g, b = tint_fn(int(val))
            safe = ch.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            parts.append(f'<span style="color:#{r:02x}{g:02x}{b:02x}">{safe}</span>')
        rows.append("".join(parts))
    return "\n".join(rows)

# ── Build each panel ─────────────────────────────────────────────────
panels = []
for name, subtitle, ramp_key, contrast, sharpness, edge_passes, local_c, tint_fn, bg, fs in STYLES:
    print(f"Rendering {name}…", flush=True)
    arr = load_and_process(IMG, WIDTH, contrast, sharpness, edge_passes, local_c)
    body = arr_to_html(arr, ramp_key, tint_fn)
    panels.append((name, subtitle, body, bg, fs))

print("Building gallery HTML…", flush=True)

panel_html = ""
for name, subtitle, body, bg, fs in panels:
    panel_html += f"""
    <div class="panel">
      <div class="label"><span class="title">{name}</span><br><span class="sub">{subtitle}</span></div>
      <pre style="font-size:{fs};background:{bg}">{body}</pre>
    </div>"""

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ASCII Portrait Gallery</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    background:#111;
    font-family: sans-serif;
    padding: 20px;
  }}
  h1 {{
    color:#aaa;
    text-align:center;
    font-size:18px;
    letter-spacing:3px;
    text-transform:uppercase;
    margin-bottom:24px;
  }}
  .grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
  }}
  .panel {{
    background: #000;
    border: 1px solid #333;
    border-radius: 6px;
    overflow: hidden;
  }}
  .label {{
    padding: 8px 12px;
    background: #1a1a1a;
    border-bottom: 1px solid #333;
  }}
  .title {{ color:#e0e0e0; font-size:13px; font-weight:bold; }}
  .sub   {{ color:#888;    font-size:11px; }}
  pre {{
    font-family: 'Courier New', Courier, monospace;
    line-height: 1.0;
    letter-spacing: 0.1px;
    white-space: pre;
    text-rendering: optimizeSpeed;
    padding: 6px;
  }}
</style>
</head>
<body>
<h1>ASCII Portrait — Style Samples</h1>
<div class="grid">{panel_html}
</div>
</body>
</html>"""

out = "/home/eduardo/ascii_gallery.html"
with open(out, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Gallery saved: {out}")
