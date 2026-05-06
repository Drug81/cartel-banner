# 💀 Cartel Banner

> A high-contrast woodcut ASCII art terminal banner, auto-scaled to your terminal width.

<table align="center"><tr>
<td align="center"><b>White Woodcut</b><br><img src="preview_terminal.png" alt="White terminal preview" width="380"/></td>
<td align="center"><b>Green Variant</b><br><img src="preview_terminal_green.png" alt="Green terminal preview" width="380"/></td>
</tr></table>

---

## Full Resolution Preview

<p align="center">
  <img src="preview.png" alt="Full ASCII portrait" width="500"/>
</p>

---

## Features

- **Auto-scales** to your terminal width — 6 pre-rendered sizes (55 to 155 columns)
- **Woodcut style** — bold block characters, extreme contrast, pure black & white
- **Green variant** included for a hacker-terminal aesthetic
- **Per-character ANSI colour shading** for depth and texture
- **Displays system info** (user, kernel, date) below the portrait on every new shell

---

## Installation

### 1. Clone

```bash
git clone https://github.com/Drug81/cartel-banner.git
cd cartel-banner
```

### 2. Dependencies

```bash
pip install pillow numpy scipy
```

### 3. Generate banner sizes

```bash
python3 ascii_banner_white.py   # white woodcut (default)
# python3 ascii_banner_green.py # green hacker variant
```

This writes pre-rendered ANSI files to `~/.cache/banner/`.

### 4. Add to `~/.zshrc` or `~/.bashrc`

```bash
# ─────────────────────────────────────────────────────
# Hacker startup banner
# ─────────────────────────────────────────────────────
_hacker_banner() {
    local G='\033[0;32m' C='\033[0;36m' NC='\033[0m'
    local cols=${COLUMNS:-$(tput cols 2>/dev/null || echo 80)}
    local banner
    if   (( cols >= 160 )); then banner=~/.cache/banner/portrait_155.sh
    elif (( cols >= 115 )); then banner=~/.cache/banner/portrait_110.sh
    elif (( cols >= 95  )); then banner=~/.cache/banner/portrait_90.sh
    elif (( cols >= 75  )); then banner=~/.cache/banner/portrait_70.sh
    elif (( cols >= 60  )); then banner=~/.cache/banner/portrait_55.sh
    else return; fi
    [[ -f $banner ]] && source "$banner"
    echo -e "${G}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${C}  ⚔  $(whoami)@$(hostname -s)${NC}"
    echo -e "${G}  ⚙  $(uname -r)${NC}"
    echo -e "${C}  ⌚  $(date '+%A %d %b %Y  %H:%M:%S')${NC}"
    echo -e "${G}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
}
[[ $- == *i* ]] && _hacker_banner
```

---

## Banner Sizes

Automatically selected based on `$COLUMNS`:

| Terminal width | Portrait width | Rows |
|:-:|:-:|:-:|
| ≥ 160 | 155 cols | 87 rows |
| ≥ 115 | 110 cols | 62 rows |
| ≥ 95  | 90 cols  | 50 rows |
| ≥ 75  | 70 cols  | 39 rows |
| ≥ 60  | 55 cols  | 31 rows |
| < 60  | hidden   | —      |

---

## Files

| File | Description |
|------|-------------|
| `ascii_banner_white.py` | Generates white woodcut sizes → `~/.cache/banner/` |
| `ascii_banner_green.py` | Generates green variant sizes |
| `ascii_gallery.py` | Renders 6 style variations as an HTML gallery |
| `ascii_style2_compare.py` | White vs green side-by-side HTML comparison |
| `ascii_portrait_engraving.html` | 800-col ultra-detail HTML render |
| `style2_woodcut_white.html` | Archived white woodcut HTML |
| `banner_sizes/` | Pre-rendered ANSI terminal files (55–155 cols) |
| `portrait.jpg` | Source engraving image |
| `preview_terminal.png` | Terminal screenshot |
| `preview.png` | Full portrait screenshot |

---

## Customisation

To use a different image, replace `portrait.jpg` and re-run the generator:

```bash
cp your_image.jpg portrait.jpg
python3 ascii_banner_white.py
```

Tune contrast and sharpness in the script's `process()` function to taste.

---

<p align="center">Made with Python · Pillow · NumPy · SciPy</p>
