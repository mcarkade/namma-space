"""Printable floor markers M1-M12: one numbered ArUco (4x4_50) square per A4 page, 16.9 cm black square.

Usage: python setup/make_markers.py Namma_markers_M1-M12_A4.pdf   Print at 100% scale, not fit to page.
"""
import sys, cv2
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
W, H, side = 2480, 3508, 2000  # A4 at 300 dpi; marker 2000 px = 16.9 cm
try: font = ImageFont.truetype("arialbd.ttf", 220); small = ImageFont.truetype("arial.ttf", 70)
except OSError: font = small = ImageFont.load_default()
pages = []
for i in range(1, 13):
    m = cv2.aruco.generateImageMarker(d, i, side, borderBits=1)
    page = Image.new("L", (W, H), 255)
    page.paste(Image.fromarray(m), ((W - side) // 2, 420))
    dr = ImageDraw.Draw(page)
    dr.text((W // 2, 2700), f"M{i}", font=font, fill=0, anchor="mm")
    dr.text((W // 2, 3050), "Namma Space marker  |  tape flat on the floor, do not fold", font=small, fill=0, anchor="mm")
    dr.text((W // 2, 3170), "ArUco 4x4_50, black square 16.9 cm", font=small, fill=0, anchor="mm")
    pages.append(page.convert("RGB"))
pages[0].save(out, save_all=True, append_images=pages[1:], resolution=300)
print("ok", len(pages))


