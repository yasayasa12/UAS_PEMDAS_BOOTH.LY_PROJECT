from pathlib import Path

BG, PINK, DEEP, TXT, SOFT = "#FFF3F7", "#F6B8CC", "#E07BA0", "#7A3E55", "#F2E4EA"
SERIF, SANS = "Georgia", "Helvetica"
W, H, PW, PH, PAD, GAP = 600, 1840, 520, 390, 40, 30
SLOTS = [(PAD, PAD + i * (PH + GAP)) for i in range(4)]
DATA = Path.home() / "booth.ly-gallery"
STRIPS, PHOTOS = DATA / "strips", DATA / "photos"
FRAMEDIR = Path(__file__).parent / "frames"
for d in (STRIPS, PHOTOS):
    d.mkdir(parents=True, exist_ok=True)
FILTERS = ["Original", "B&W", "Sepia", "Warm", "Cool", "Rose"]
COLORS = ["#FFFFFF", "#FFE3EA", "#FFF1C9", "#DCEBFF", "#E6F7E1", "#EBDDFF"]

INK, MUTED = "#3A3F5C", "#8A7A85"  # warna teks homepage
INSPODIR = Path(__file__).parent / "assets" / "inspo"  # foto untuk strip inspo di homepage

INK, MUTED = "#3A3F5C", "#8A7A85"
INSPODIR = Path(__file__).parent / "assets" / "inspo"