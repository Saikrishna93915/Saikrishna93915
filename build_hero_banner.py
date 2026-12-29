from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

ROOT = Path(__file__).resolve().parent
portrait_path = ROOT / "character-portrait.png"
out_path = ROOT / "hero-banner.png"
portrait = Image.open(portrait_path).convert("RGBA")

W, H = 1100, 420
img = Image.new("RGB", (W, H), "#0b0d16")
px = img.load()
# Subtle purple/navy gradient
for y in range(H):
    for x in range(W):
        t = (x / W * 0.55 + y / H * 0.45)
        px[x, y] = (int(10 + 20*t), int(11 + 8*t), int(24 + 28*t))
draw = ImageDraw.Draw(img, "RGBA")
draw.rounded_rectangle((0, 0, W-1, H-1), radius=26, outline=(85, 70, 140, 100), width=2)
draw.rectangle((0, 0, W, 5), fill=(34, 211, 238, 220))

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

draw.ellipse((700, 50, 1000, 350), fill=(124, 58, 237, 28))
draw.text((65, 100), "OPEN TO COLLABORATIONS", font=font(18), fill="#67e8f9")
draw.text((65, 165), "Hi, I'm Sai Krishna", font=font(56, True), fill="#ffffff")
draw.text((68, 220), "Software Engineer", font=font(24, True), fill="#22d3ee")
draw.text((68, 270), "Full-stack development · Cybersecurity · AI", font=font(19), fill="#c4b5fd")
draw.text((68, 335), "Building useful products and exploring secure technology.", font=font(15), fill="#94a3b8")

# Circular anime portrait, embedded directly into the banner PNG.
portrait.thumbnail((164, 164), Image.Resampling.LANCZOS)
mask = Image.new("L", portrait.size, 0)
ImageDraw.Draw(mask).ellipse((0, 0, portrait.width-1, portrait.height-1), fill=255)
portrait.putalpha(mask)
cx, cy, diameter = 915, 190, 152
portrait = portrait.resize((diameter, diameter), Image.Resampling.LANCZOS)
img.paste(portrait, (cx-diameter//2, cy-diameter//2), portrait)
draw = ImageDraw.Draw(img, "RGBA")
draw.ellipse((cx-78, cy-78, cx+78, cy+78), outline=(34, 211, 238, 220), width=3)
# Neon orbit ring
draw.arc((cx-102, cy-102, cx+102, cy+102), start=205, end=510, fill=(34, 211, 238, 255), width=5)
draw.arc((cx-102, cy-102, cx+102, cy+102), start=25, end=150, fill=(244, 114, 182, 255), width=5)
img.save(out_path, "PNG", optimize=True)
print(f"Generated {out_path}")
