"""Fungsi gambar: bikin frame, susun photostrip, filter."""
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
from config import *


# ---------- image helpers ----------
def font(size):
    for f in ("georgia.ttf", "Georgia.ttf", "DejaVuSerif.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def gradient(c1, c2, dots=False):
    im = ImageOps.colorize(Image.linear_gradient("L").resize((W, H)), c1, c2)
    if dots:
        d = ImageDraw.Draw(im)
        for x in range(20, W, 60):
            for y in range(20, H, 60):
                d.ellipse((x, y, x + 8, y + 8), fill="#FFFFFF")
    return im


def build_frames():
    fr = [{"name": "Classic", "kind": "classic", "bg": Image.new("RGB", (W, H), "white")}]
    for n, g in [("Peach Blush", gradient("#FFE3EA", "#FFC2D4")),
                 ("Lilac Dream", gradient("#F3E5FF", "#FFC9E0")),
                 ("Polka Pink", gradient("#FFF0F5", "#FFD6E4", True))]:
        fr.append({"name": n, "kind": "aesthetic", "bg": g})
    exts = (".png", ".jpg", ".jpeg", ".webp")
    files = [p for p in sorted(FRAMEDIR.iterdir()) if p.suffix.lower() in exts] if FRAMEDIR.exists() else []
    print(f"[booth.ly] folder frames: {FRAMEDIR} | ditemukan {len(files)} gambar")
    for p in files:
        fr.append({"name": p.stem.replace("_", " ").title(), "kind": "aesthetic",
                   "bg": ImageOps.fit(Image.open(p).convert("RGB"), (W, H))})  # dipotong, bukan ditarik
    return fr


def render(bg, photos, color=None):
    im = bg.copy() if color is None else Image.new("RGB", (W, H), color)
    d = ImageDraw.Draw(im)
    for (x, y), p in zip(SLOTS, photos):
        if p:
            im.paste(ImageOps.fit(p, (PW, PH)), (x, y))
        else:
            d.rounded_rectangle((x, y, x + PW, y + PH), 12, fill=SOFT)
    d.text((W / 2, H - 80), "booth.ly", font=font(64), fill=TXT, anchor="mm")
    return im


def apply_filter(im, name):
    if name == "B&W":
        return ImageOps.grayscale(im).convert("RGB")
    if name == "Sepia":
        return ImageOps.colorize(ImageOps.grayscale(im), "#2b1a0e", "#f5deb3")
    if name in ("Warm", "Cool"):
        r, g, b = im.split()
        up, down = (r, b) if name == "Warm" else (b, r)
        up = up.point(lambda v: min(255, int(v * 1.12)))
        down = down.point(lambda v: int(v * 0.88))
        return Image.merge("RGB", (up, g, down) if name == "Warm" else (down, g, up))
    if name == "Rose":
        im = Image.blend(im, Image.new("RGB", im.size, "#FFB6C8"), 0.2)
        return ImageEnhance.Brightness(im).enhance(1.05).filter(ImageFilter.GaussianBlur(0.5))
    return im


PASTEL = ["#FFD6E4", "#E8D2FF", "#FFF1C9", "#DCEBFF", "#D9F2E6"]
CREAM = "#FBF4EC"


def inspo_images():
    """Gambar untuk strip hiasan di homepage, dibaca dari folder assets/inspo.
    Mengembalikan (strip_utuh, foto_satuan):
    - file berawalan "strip" (strip_1.png, strip_2.png, ...) dianggap strip utuh, dipakai apa adanya
    - file lain dianggap foto satuan, disusun otomatis ke dalam strip krem"""
    exts = (".png", ".jpg", ".jpeg", ".webp")
    files = [p for p in sorted(INSPODIR.iterdir()) if p.suffix.lower() in exts] if INSPODIR.exists() else []
    whole = [Image.open(p).convert("RGBA") for p in files if p.stem.lower().startswith("strip")][:4]  # RGBA: transparansi dipertahankan
    singles = [Image.open(p).convert("RGB") for p in files if not p.stem.lower().startswith("strip")][:16]
    return whole, singles


def inspo_strip(k, whole, singles, h, ang):
    """Strip hiasan ke-k setinggi h piksel, dimiringkan ang derajat, latar transparan."""
    if k < len(whole):  # strip utuh buatanmu sendiri
        im = whole[k]
        box = im.getchannel("A").getbbox()  # buang tepi transparan agar ukurannya pas
        if box:
            im = im.crop(box)
    else:  # susun dari foto satuan; kalau belum ada, pakai kotak pastel
        if singles:
            ph = [singles[(k * 4 + i) % len(singles)] for i in range(4)]
        else:
            ph = [Image.new("RGB", (PW, PH), PASTEL[(k + i) % 5]) for i in range(4)]
        im = render(None, ph, CREAM)
    im = im.convert("RGBA").resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im.rotate(ang, expand=True, resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))


def cluster(items):
    """Gabung beberapa strip [(gambar, (x, y)), ...] jadi satu gambar transparan,
    supaya bagian yang tumpang tindih tetap rapi."""
    w = max(x + im.width for im, (x, y) in items)
    h = max(y + im.height for im, (x, y) in items)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for im, pos in items:
        out.alpha_composite(im, pos)
    return out