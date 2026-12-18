"""使い方: python3 build.py
 1) assets/raw/*.png を assets/photos/*.jpg に変換（無い画像は仮の色板を作る）
 2) index.src.html の画像を data URI で埋め込んで index.html を出力（1ファイルで完結）
"""
import base64, re, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).parent
RAW, PH = ROOT / "assets/raw", ROOT / "assets/photos"
PH.mkdir(parents=True, exist_ok=True)
NAMES = {"hero_woman":"p","worry_woman":"p","case1":"p","case2":"p","case3":"p","advisor_f":"p","advisor_m":"p","line_woman":"p","consult":"l","future_man":"l","trap1":"l","sup1":"l","sup2":"l","sup3":"l","r1":"l","r2":"l","r3":"l","rewrite":"l","cost":"l","check5":"l","fit":"l","trap1":"l","trap2":"l","trap3":"l","team":"l"}

def convert():
    for name, kind in NAMES.items():
        src, dst = RAW / f"{name}.png", PH / f"{name}.jpg"
        if src.exists():
            im = Image.open(src).convert("RGB")
            w = 720 if kind == "p" else 900
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            im.save(dst, "JPEG", quality=82, optimize=True, progressive=True)
            print("photo", name, dst.stat().st_size // 1024, "KB")
        elif not dst.exists():
            size = (704, 960) if kind == "p" else (896, 640)
            im = Image.new("RGB", size, "#cfe9d6"); d = ImageDraw.Draw(im)
            d.ellipse([size[0]*.3, size[1]*.18, size[0]*.7, size[1]*.18+size[0]*.4], fill="#a9d7b6")
            d.rounded_rectangle([size[0]*.15, size[1]*.55, size[0]*.85, size[1]*1.2], 160, fill="#a9d7b6")
            im.save(dst, "JPEG", quality=70); print("placeholder", name)

def inline():
    html = (ROOT / "index.src.html").read_text(encoding="utf-8")
    def rep(m):
        p = ROOT / m.group(1)
        return "data:image/jpeg;base64," + base64.b64encode(p.read_bytes()).decode()
    html = re.sub(r'(?<=")(assets/photos/[A-Za-z0-9_]+\.jpg)(?=")', rep, html)
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("index.html", (ROOT / "index.html").stat().st_size // 1024, "KB")

convert(); inline()
