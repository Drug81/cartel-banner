from PIL import Image, ImageEnhance, ImageFilter
import numpy as np

IMG = "/home/eduardo/Pictures/9de0133cdc41f941ec0c5f4aba52dbf1.jpg"
WIDTH = 600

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

def arr_to_html(arr, tint_fn):
    n = len(RAMP) - 1
    rows = []
    for row in arr:
        parts = []
        for val in row:
            idx = max(0, min(n, int((255 - val) / 255.0 * n)))
            ch = RAMP[idx]
            r, g, b = tint_fn(int(val))
            safe = ch.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
            parts.append(f'<span style="color:#{r:02x}{g:02x}{b:02x}">{safe}</span>')
        rows.append("".join(parts))
    return "\n".join(rows)

def make_html(title, body, bg):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    background:{bg};
    display:flex;
    flex-direction:column;
    align-items:center;
    padding:24px 10px;
    min-height:100vh;
  }}
  h1 {{
    color:#aaa;
    font-family:sans-serif;
    font-size:14px;
    letter-spacing:3px;
    text-transform:uppercase;
    margin-bottom:16px;
  }}
  pre {{
    font-family:'Courier New', Courier, monospace;
    font-size:3.8px;
    line-height:1.0;
    letter-spacing:0.1px;
    white-space:pre;
    background:{bg};
    text-rendering:optimizeSpeed;
  }}
</style>
</head>
<body>
<h1>{title}</h1>
<pre>{body}</pre>
</body>
</html>"""

print("Processing image…", flush=True)
arr = process(IMG, WIDTH)

# ── Style 2A: Classic white on black ────────────────────────────────
print("Rendering Style 2 — White…", flush=True)
body_white = arr_to_html(arr, lambda bv: (bv, bv, bv))
with open("/home/eduardo/style2_white.html", "w", encoding="utf-8") as f:
    f.write(make_html("Style 2 — Woodcut · White", body_white, "#000000"))

# ── Style 2B: Green on black (hacker terminal) ───────────────────────
print("Rendering Style 2 — Green…", flush=True)
def green_tint(bv):
    # Dark pixels stay near black, bright pixels glow bright green
    g = min(255, int(bv * 1.1))
    r = max(0,   int(bv * 0.15))
    b = max(0,   int(bv * 0.20))
    return (r, g, b)

body_green = arr_to_html(arr, green_tint)
with open("/home/eduardo/style2_green.html", "w", encoding="utf-8") as f:
    f.write(make_html("Style 2 — Woodcut · Green", body_green, "#000300"))

print("Done — both files saved.")
print("  /home/eduardo/style2_white.html")
print("  /home/eduardo/style2_green.html")
