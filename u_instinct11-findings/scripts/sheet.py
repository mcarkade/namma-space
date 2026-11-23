"""Contact sheet of numbered photos: sheet.py OUT.png N1 N2 ... (photo numbers 1..640)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
out, nums = sys.argv[1], [int(a) for a in sys.argv[2:]]
W, H, cols = 320, 240, 6
rows = -(-len(nums) // cols)
sheet = Image.new("RGB", (cols * W, rows * H), "white")
for i, n in enumerate(nums):
    im = ImageOps.exif_transpose(Image.open(Path.home() / f"Downloads/NammaPhotoCapture/{n:03d}.JPG"))
    im.thumbnail((W - 4, H - 4))
    x, y = (i % cols) * W, (i // cols) * H
    sheet.paste(im, (x + 2, y + 2))
    d = ImageDraw.Draw(sheet)
    d.rectangle([x + 2, y + 2, x + 52, y + 20], fill="black")
    d.text((x + 6, y + 5), str(n), fill="yellow")
sheet.save(out)
