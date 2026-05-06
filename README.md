# Cartel Banner

ASCII art terminal banner generated from a high-contrast engraving portrait.  
Auto-scales to your terminal width on every new shell session.

## Preview

**Style: Woodcut White** — pure greyscale, bold block fills, high contrast.

## Installation

1. Clone the repo:
   ```bash
   git clone https://github.com/Drug81/cartel-banner.git
   cd cartel-banner
   ```

2. Install dependencies:
   ```bash
   pip install pillow numpy scipy
   ```

3. Generate banner sizes:
   ```bash
   python3 ascii_banner_white.py   # white woodcut (current)
   # python3 ascii_banner_green.py # green variant
   ```

4. Add to your `~/.zshrc` or `~/.bashrc`:
   ```bash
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

## Files

| File | Description |
|------|-------------|
| `ascii_banner_white.py` | Generates white woodcut banner sizes |
| `ascii_banner_green.py` | Generates green variant banner sizes |
| `ascii_gallery.py` | Renders all 6 style variations as HTML gallery |
| `ascii_style2_compare.py` | Side-by-side white vs green comparison |
| `ascii_portrait_engraving.html` | Full 800-col ultra-detail HTML render |
| `style2_woodcut_white.html` | White woodcut HTML version (archived) |
| `banner_sizes/` | Pre-rendered terminal banner sizes (55–155 cols) |
| `portrait.jpg` | Source image |

## Banner Sizes

Auto-selected based on `$COLUMNS`:

| Terminal width | Portrait width |
|---|---|
| ≥ 160 | 155 cols |
| ≥ 115 | 110 cols |
| ≥ 95  | 90 cols  |
| ≥ 75  | 70 cols  |
| ≥ 60  | 55 cols  |
