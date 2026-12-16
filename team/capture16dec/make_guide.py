"""Render the team's 16 December field guide. Run with Python 3 and ReportLab."""

import math
import os
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

W, H, M = 432, 768, 22
B = W - M
U = W - 2 * M
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("new-sac-16-dec.pdf")
fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
for name, fname in [("Body", "segoeui"), ("Bold", "segoeuib"), ("Semi", "seguisb")]:
    pdfmetrics.registerFont(TTFont(name, str(fonts / (fname + ".ttf"))))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Bold", italic="Body", boldItalic="Bold")
c = canvas.Canvas(str(OUT), pagesize=(W, H), pageCompression=1, lang="en-IN", invariant=1)
c.setTitle("New SAC • 16 December 2026 | Namma Space capture")
c.setSubject("IIT Bombay • Auditorium and outer passages • Field copy")
c.setAuthor("Abhinav Pullela and Siddhant")
c.setCreator("mcarkade")
c.setViewerPreference("DisplayDocTitle", "true")
c.setLineCap(1)
c.setLineJoin(1)
ink = "#10283F"
body = "#193247"
muted = "#334F65"
blue = "#1156A4"
teal = "#006854"
light = "#EFF5FA"
green = "#E6F5F1"
line = "#C4D4E1"
pale = "#D7E5F1"
white = "#FFFFFF"
gold = "#96510A"
amber = "#FFF1D9"
gray = "#8DA7BC"
red = "#A43329"
rose = "#FCECE8"


def col(x):
    return colors.HexColor(x)


def box(x, y, w, h, bg, edge=None, r=0, lw=1):
    c.setLineWidth(lw)
    c.setFillColor(col(bg))
    c.setStrokeColor(col(edge or bg))
    c.roundRect(x, H - y - h, w, h, r, fill=1, stroke=bool(edge))


def seg(x, y, u, v, color=ink, w=1.4):
    c.setLineWidth(w)
    c.setStrokeColor(col(color))
    c.line(x, H - y, u, H - v)


def path(pts, color=ink, w=2, dash=None):
    c.saveState()
    c.setStrokeColor(col(color))
    c.setLineWidth(w)
    if dash:
        c.setDash(dash)
    p = c.beginPath()
    p.moveTo(pts[0][0], H - pts[0][1])
    for t in pts[1:]:
        if len(t) == 2:
            p.lineTo(t[0], H - t[1])
        else:
            p.curveTo(t[0], H - t[1], t[2], H - t[3], t[4], H - t[5])
    c.drawPath(p)
    c.restoreState()


def poly(pts, color, edge=None):
    p = c.beginPath()
    p.moveTo(pts[0][0], H - pts[0][1])
    for x, y in pts[1:]:
        p.lineTo(x, H - y)
    p.close()
    c.setFillColor(col(color))
    c.setStrokeColor(col(edge or color))
    c.setLineWidth(1)
    c.drawPath(p, stroke=bool(edge), fill=1)


def dot(x, y, r, fill, stroke=None, w=1.6):
    c.setFillColor(col(fill))
    c.setStrokeColor(col(stroke or fill))
    c.setLineWidth(w)
    c.circle(x, H - y, r, stroke=bool(stroke), fill=1)


def label(x, y, s, size=15, font="Semi", color=ink, align="left", limit=None):
    width = pdfmetrics.stringWidth(s, font, size)
    x = x - (width / 2 if align == "center" else width if align == "right" else 0)
    if x < -0.1 or x + width > W + 0.1 or (limit and width > limit):
        print("WIDTH", s, round(width, 2), x, limit)
    c.setFillColor(col(color))
    c.setFont(font, size)
    c.drawString(x, H - y - size * 0.79, s)


def txt(y, s, x=M, w=U, sz=17, ld=22, color=body, font="Body"):
    p = Paragraph(
        s,
        ParagraphStyle(
            "t",
            fontName=font,
            fontSize=sz,
            leading=ld,
            textColor=col(color),
            spaceBefore=0,
            spaceAfter=0,
            splitLongWords=0,
            allowWidows=1,
            allowOrphans=1,
        ),
    )
    _, h = p.wrap(w, 2000)
    p.drawOn(c, x, H - y - h)
    return y + h


def tip(y, title, copy, style="blue", sz=16.3, ld=21):
    bg, fg = {"blue": (light, blue), "green": (green, teal), "amber": (amber, gold)}[style]
    s = f'<b><font color="{fg}">{title}</font></b> {copy}'
    p = Paragraph(
        s, ParagraphStyle("tip", fontName="Body", fontSize=sz, leading=ld, textColor=col(body))
    )
    _, h = p.wrap(U - 28, 2000)
    box(M, y, U, h + 22, bg, r=8)
    p.drawOn(c, M + 14, H - y - h - 10)
    return y + h + 22


def head(x, y, deg, color=blue, r=6):
    d = math.radians(deg)
    u, v = math.cos(d), math.sin(d)
    poly(
        [
            (x + u * r, y + v * r),
            (x - u * r * 0.85 + v * r * 0.87, y - v * r * 0.85 - u * r * 0.87),
            (x - u * r * 0.85 - v * r * 0.87, y - v * r * 0.85 + u * r * 0.87),
        ],
        color,
    )


def arrow(x, y, u, v, color=blue, w=2.8, size=6, back=False):
    a = math.atan2(v - y, u - x)
    da = math.degrees(a)
    seg(x, y, u - size * 0.7 * math.cos(a), v - size * 0.7 * math.sin(a), color, w)
    head(u - size * 0.6 * math.cos(a), v - size * 0.6 * math.sin(a), da, color, size)
    if back:
        head(x + size * 0.6 * math.cos(a), y + size * 0.6 * math.sin(a), da + 180, color, size)


def mark(x, y, s, fg=blue, r=10):
    dot(x, y, r, fg)
    label(x, y - 5.9, s, 13.2, "Bold", white, "center")


def item(y, n, s, fg=blue, sz=17, ld=22, space=11):
    mark(M + 11, y + 12, str(n), fg, 10.6)
    return txt(y, s, M + 33, U - 33, sz, ld) + space


def link(dest, x, y, w, h):
    c.linkRect("", f"p{dest}", (x, H - y - h, x + w, H - y), relative=0, thickness=0)


def start(num, title, kicker, tone=blue):
    c.setLineCap(1)
    c.setLineJoin(1)
    c.bookmarkPage(f"p{num}", fit="Fit")
    c.addOutlineEntry(title, f"p{num}", 0)
    label(M, 20, kicker, 14, "Bold", tone, limit=U)
    label(M, 45, title, 29.2, "Bold", ink, limit=U)


def end(num, y):
    print("page", num, "bottom", round(y, 1), "remaining", round(723 - y, 1))
    seg(M, 731, B, 731, line, 1)
    label(M, 741, "Abhinav Pullela · mcarkade", 12.3, "Semi", muted)
    if num > 1:
        label(300, 740, "Slot plan", 13.4, "Bold", blue, "center")
        link(1, 248, 729, 100, 38)
    label(B, 740, f"{num} of 11", 13.2, "Semi", muted, "right")
    c.showPage()


def seatbank(x, y, w, h, rows=5):
    for j in range(rows):
        yy = y + j * h / rows
        n = max(2, round(w / 14))
        dx = w / n
        for i in range(n):
            box(x + dx * i, yy, dx - 2, h / rows * 0.54, "#CEDDEA", r=2.1)
            seg(
                x + dx * i + 1,
                yy + h / rows * 0.52,
                x + dx * (i + 1) - 3,
                yy + h / rows * 0.52,
                "#8DA8BD",
                1.6,
            )


# The first screen doubles as the operator's timer and a linked index.
start(1, "New SAC, IIT Bombay", "NAMMA SPACE     •     16 DECEMBER 2026")
y = txt(
    87,
    "<b>Two walks, one doorway.</b> Start and finish both on the same floor seam facing the hall. We call that spot <b>Home</b>.",
    sz=17,
    ld=22,
)
y = tip(
    y + 11,
    "Under 40 minutes total.",
    "Run one timer from the organiser’s signal. Count pauses. Finish by minute 37, sooner if covered.",
    "amber",
    16.2,
    20.6,
)
rows = [
    ("Before slot", "Set the camera", 2),
    ("Framing", "Where to point the lens", 3),
    ("0–3 min", "Pick Home and measure", 4),
    ("90° turn", "Before, halfway and after", 5),
    ("U-turn", "Dead ends and branches", 6),
    ("3–24 min", "Clip 1    Auditorium", 7),
    ("At Home", "Stop and restart", 8),
    ("24–33 min", "Clip 2    Outer passages", 9),
    ("All clips", "Siddhant’s notes", 10),
    ("33–37 min", "Check both clips and leave", 11),
]
y += 10
for t, s, n in rows:
    seg(M, y, B, y, line, 0.85)
    label(M + 1, y + 8, t, 15.2, "Bold", blue)
    label(M + 94, y + 8, s, 16.2, "Semi", ink, limit=255)
    label(B - 15, y + 8, str(n), 15.5, "Bold", muted, "right")
    path([(B - 7, y + 11), (B - 2, y + 16), (B - 7, y + 21)], blue, 1.8)
    link(n, M, y, U, 35)
    y += 35
seg(M, y, B, y, line, 0.85)
y = txt(y + 10, "<b>Abhinav films.</b> Siddhant times and logs the walks.", sz=16.2, ld=20)
y = txt(
    y + 7,
    "Confirm the entrance and allowed areas on floor 3. Ask for the hall lights. Report back on floor 2 as directed.",
    sz=16.2,
    ld=20,
)
end(1, y)

# Set the camera before the clock starts.
start(2, "Set the camera", "BEFORE THE SLOT    •    ABHINAV")
y = txt(
    87,
    "Charge the OnePlus. Check space for 40 minutes of video. Aim for <b>10 GB free</b> or more. Turn on Do Not Disturb and wipe the rear lens.",
    sz=16.7,
    ld=21.4,
)
box(22, 170, 170, 94, ink, r=13)
box(29, 176, 156, 82, "#DCE8ED", r=7)
poly(
    [(29, 243), (86, 221), (149, 221), (185, 243), (185, 251), (181, 258), (32, 258), (29, 253)],
    "#ADBFC8",
)
box(91, 188, 43, 49, ink, r=1)
box(95, 192, 35, 45, "#6C8899")
seg(112, 192, 112, 237, ink, 2)
seg(29, 243, 91, 236, white, 1.7)
seg(134, 236, 185, 243, white, 1.7)
box(35, 181, 49, 19, ink, r=5)
dot(42, 190.5, 3.3, "#FF6F67")
label(48, 184, "00:08", 11.5, "Bold", white)
dot(165, 218, 12, white)
box(159, 212, 12, 12, "#D24737", r=2)
label(208, 171, "Stock camera · Video", 17, "Bold", ink)
label(208, 195, "0.6×    1080p    30 fps", 17.2, "Bold", blue, limit=199)
txt(219, "Landscape. HDR off. Ultra Steady off if shown.", 208, 200, 15.6, 20, muted)
y = txt(
    277,
    "<b>Select 1080p30, then 0.6×.</b> Check the frame stays wide as recording starts. Keep the same lens.",
    sz=16.5,
    ld=21.3,
)
seg(M, 333, B, 333, line)
label(M, 345, "How to hold it", 19.4, "Bold", ink)
t = 381
box(M, t, 188, 130, light, r=9)
box(222, t, 188, 130, light, r=9)
# Operator view. Two hands brace the phone at its short edges.
box(52, t + 21, 126, 63, ink, r=9)
box(58, t + 27, 114, 51, "#C9DEE9", r=4)
poly(
    [(59, t + 70), (94, t + 58), (135, t + 58), (171, t + 71), (171, t + 77), (59, t + 77)],
    "#8AA7B7",
)
box(98, t + 34, 33, 29, ink)
box(102, t + 38, 25, 25, "#6E90A7")
seg(114, t + 39, 114, t + 63, white, 1)
for side in [-1, 1]:

    def m(a):
        return 115 + side * a

    poly(
        [
            (m(52), t + 93),
            (m(45), t + 68),
            (m(62), t + 55),
            (m(63), t + 40),
            (m(72), t + 43),
            (m(76), t + 65),
            (m(68), t + 93),
        ],
        "#F2BA89",
        gold,
    )
    seg(m(67), t + 60, m(51), t + 67, "#F2BA89", 11)
    seg(m(53), t + 67, m(49), t + 69, "#FFE0B5", 4)
    poly([(m(48), t + 99), (m(48), t + 86), (m(70), t + 86), (m(72), t + 99)], blue)
label(116, t + 105, "Both hands", 14.5, "Bold", ink, "center")
# Side view. The camera is slightly nose down. The dashed line is horizontal.
dot(251, t + 25, 10, ink)
seg(252, t + 42, 252, t + 85, ink, 10)
path([(253, t + 44), (266, t + 68), (290, t + 47)], blue, 7)
seg(288, t + 32, 284, t + 56, ink, 5)
dot(290, t + 35, 3, teal)
path([(295, t + 35), (391, t + 35)], gray, 1.3, [4, 3])
arrow(294, t + 35, 390, t + 50, teal, 2.8, 5)
label(346, t + 10, "Level", 13, "Semi", muted, "center")
label(345, t + 59, "5–10° down", 14.2, "Bold", teal, "center")
seg(235, t + 90, 397, t + 90, line)
label(316, t + 105, "Side view", 14.5, "Bold", ink, "center")
y = txt(
    522,
    "Elbows in. Hold at chest height. Keep fingers clear of the lenses. Hold the horizon level and tilt slightly down to see the floor edge.",
    sz=16.5,
    ld=21,
)
y = tip(
    y + 12,
    "10-second test.",
    "Where allowed, film a doorway crossing. Check the timer. Replay it. If blurry, slow down. If glare hides the sign, change your angle.",
    "green",
    16.1,
    20.7,
)
end(2, y)


# This is an illustrative pinhole projection of one possible room, not an inferred venue layout.
def roomview(x, y, w, h):
    c.saveState()
    clip = c.beginPath()
    clip.roundRect(x, H - y - h, w, h, 10)
    c.clipPath(clip, stroke=0, fill=0)
    box(x, y, w, h, "#E5EDF3")
    yaw = math.radians(16)
    pitch = math.radians(8)
    k = w * 0.49

    def p(a, b, z):
        right = math.cos(yaw) * a - math.sin(yaw) * z
        d = math.sin(yaw) * a + math.cos(yaw) * z
        up = b - 1.42
        pose = d * math.cos(pitch) - up * math.sin(pitch)
        return x + w * 0.5 + k * right / pose, y + h * 0.5 - k * (
            math.cos(pitch) * up + math.sin(pitch) * d
        ) / pose

    def face(raw, bg, outline=None):
        poly([p(*a) for a in raw], bg, outline)

    def back(a, b, r, s, z, bg):
        face([(a, b, z), (a, s, z), (r, s, z), (r, b, z)], bg)

    def side(a, b, z, s, u, bg):
        face([(a, b, z), (a, s, z), (a, s, u), (a, b, u)], bg)

    face([(-1.35, 0, 1), (-1.35, 0, 11), (13, 0, 11), (13, 0, 1)], "#C0CACE")
    for z in [1.8, 2.5, 3.3, 4.3, 5.5, 7, 9]:
        path([p(-1.35, 0, z), p(12, 0, z)], "#DFE6E8", 0.85)
    for a in [-0.6, 0.2, 1, 2, 3.1, 4.4]:
        path([p(a, 0, 0.8), p(a, 0, 11)], "#DDE6EA", 0.85)
    side(-1.35, 0, 1, 3.5, 11, "#AAC0D0")
    back(-1.35, 0, 13, 3.5, 11, "#DCE6EB")
    side(-1.35, 0, 1, 0.12, 11, "#536F84")
    for z in [2.1, 5.4, 8]:
        side(-1.342, 0.11, z, 2.98, z + 0.13, "#849EAE")
    back(-1.19, 0, 0.58, 2.36, 10.96, ink)
    back(-1.06, 0, 0.46, 2.22, 10.9, "#536D83")
    back(-0.34, 0, -0.28, 2.21, 10.88, "#243F55")
    back(-0.89, 2.45, 0.24, 2.8, 10.90, teal)
    back(1.15, 0.08, 9.4, 2.9, 10.95, "#A3764E")
    back(1.47, 0.55, 8.95, 2.65, 10.85, "#36566D")
    back(1.7, 0.77, 8.72, 2.49, 10.82, "#F9FCFE")
    back(1.1, 0, 9.8, 0.4, 9.4, "#704A34")
    back(1.1, 0.32, 9.8, 0.40, 9.38, "#DFA366")
    for z in [8.0, 6.95, 5.9, 4.85, 3.8, 2.75, 1.70, 0.65]:
        for j in range(9, -1, -1):
            a = 1.07 + j * 0.65
            r = a + 0.56
            side(a, 0.07, z, 0.6, z + 0.44, "#204051")
            back(a, 0.04, r, 0.38, z, "#1B3745")
            face([(a, 0.39, z), (r, 0.39, z), (r, 0.39, z + 0.5), (a, 0.39, z + 0.5)], "#609E9D")
            side(a, 0.36, z, 0.99, z + 0.1, "#17434E")
            back(a, 0.38, r, 0.99, z, "#24616B")
            back(a, 0.94, r, 1.01, z - 0.006, "#69AAA8")
    c.restoreState()
    c.setLineWidth(3.2)
    c.setStrokeColor(col(ink))
    c.roundRect(x, H - y - h, w, h, 10, fill=0, stroke=1)


start(3, "Where to point the lens", "FRAMING    •    EXAMPLE FROM A SIDE AISLE")
y = txt(
    87,
    "<b>Walk along the aisle.</b> Turn your upper body a little towards the seats. Try about 15–20° inwards. Keep the path ahead in the picture.",
    sz=16.9,
    ld=22,
)
t = 168
box(M, t, U, 163, light, r=9)

path([(53, t + 144), (53, t + 14), (121, t + 14)], gray, 2)
seg(68, t + 14, 101, t + 14, blue, 5)
poly([(99, t + 139), (54, t + 58), (54, t + 15), (260, t + 15), (260, t + 59)], "#C3E7DD")
box(142, t + 10, 157, 23, "#B8D3E1", r=2)
label(220, t + 13, "Front of hall", 14, "Bold", ink, "center")
label(85, t + 21, "Door", 12.9, "Bold", ink, "center")
for i in range(4):
    seatbank(146, t + 49 + 24 * i, 151, 24, 1)
arrow(99, t + 137, 99, t + 44, blue, 3.3, 6)
dot(99, t + 139, 6, blue, white)
arrow(100, t + 135, 129, t + 43, teal, 2.7, 5)
label(314, t + 46, "Seats", 14, "Bold", ink)
seg(308, t + 57, 295, t + 60, ink, 1.2)
label(352, t + 108, "Top view", 13.7, "Semi", muted, "center")
seg(29, t + 179, 57, t + 179, blue, 3)
head(51, t + 179, 0, blue, 4.8)
label(66, t + 171, "Walk", 14.4, "Bold", blue)
seg(136, t + 179, 164, t + 179, teal, 3)
head(158, t + 179, 0, teal, 4.8)
label(173, t + 171, "Aim", 14.4, "Bold", teal)
box(246, t + 172, 24, 14, "#C3E7DD", teal, r=2)
label(280, t + 171, "In the frame", 14.4, "Bold", teal)
roomview(25, 380, 382, 209)
y = txt(
    603,
    "<b>On the screen</b> you should see the aisle floor, the ends of several rows and something distinctive ahead, such as a doorway or the stage.",
    sz=16.4,
    ld=21.1,
)
y = txt(
    y + 7,
    "If only identical seats fill the screen, aim farther ahead. Mirror the angle on the opposite side.",
    sz=15.4,
    ld=19.5,
    color=muted,
)
end(3, y)


start(4, "Pick Home and measure", "0–3 MIN    •    BOTH OF YOU")
y = txt(
    88,
    "<b>Confirm the hall entrance.</b> Pick Home on a flat seam 3–5 m before the door or the first step. Face the entrance. The lobby may look like this.",
    sz=16.7,
    ld=21.8,
)
t = 172


def lobby_view(t):
    box(M, t, U, 170, light, r=9)
    # Sight lines from the lobby. The steps are schematic, not a measured count.
    box(35, t + 12, 362, 113, "#E1E9F0", r=6)
    poly([(35, t + 125), (117, t + 80), (320, t + 80), (397, t + 125)], "#C3D0DA")
    poly([(35, t + 12), (148, t + 35), (148, t + 90), (35, t + 125)], "#FDFCF6")
    for xx, yy, width, height in [(48, 36, 31, 83), (94, 42, 23, 61)]:
        box(xx, t + yy, width, height, "#B38663", "#815B43")
        dot(xx + width - 5, t + yy + height / 2, 1.9, ink)
    box(43, t + 73, 8, 21, "#BF453B", r=2)
    box(148, t + 12, 135, 91, white)
    box(173, t + 17, 85, 64, "#594333", ink)
    seg(215, t + 18, 215, t + 80, "#31261F", 2)
    for xx in [209, 221]:
        seg(xx, t + 44, xx, t + 55, "#F4D393", 1.6)
    poly([(173, t + 80), (258, t + 80), (274, t + 123), (157, t + 123)], "#708494")
    for k in range(6):
        seg(173 - k * 2.6, t + 81 + k * 7, 258 + k * 2.6, t + 81 + k * 7, "#DCE8EF", 2)
    poly([(300, t + 70), (397, t + 61), (397, t + 122), (300, t + 101)], "#137BA1")
    seg(300, t + 69, 396, t + 60, ink, 4)
    for xx in (324, 348, 372):
        seg(xx, t + 71, xx, t + 100 + (xx - 300) * 0.21, "#075577", 1.3)
    label(91, t + 136, "Wooden doors", 13.3, "Bold", ink, "center")
    label(216, t + 136, "Grey steps", 13.3, "Bold", ink, "center")
    label(346, t + 136, "Blue counter", 13.3, "Bold", blue, "center")


lobby_view(t)
dot(41, 364, 7, ink)
seg(41, 375, 41, 394, ink, 6)
path([(41, 394), (33, 417)], ink, 4)
seg(41, 394, 51, 417, ink, 4)
path([(44, 377), (53, 385), (68, 377)], ink, 4.4)
box(62, 370, 22, 12, blue, r=2)
dot(79, 373, 2, white)
seg(79, 373, 99, 373, gray, 1)
arrow(95, 374, 95, 419, blue, 1.5, 3.4, True)
seg(24, 419, 108, 419, gray, 1.3)
label(62, 392, "cm", 12, "Bold", blue)
y = txt(
    354,
    "<b>1   Lens height.</b> Siddhant measures from the floor straight up to the lens in cm. Keep that height as you walk.",
    x=118,
    w=292,
    sz=16.3,
    ld=21,
)
y = max(y, 421)
y = txt(
    y + 11,
    "<b>2   Measure A to B.</b> Near Home, pick two fixed floor corners on the same level, about 3 m apart or farther if the tape reaches. Note the exact corners and distance in cm.",
    sz=16.3,
    ld=21,
)
y = txt(
    y + 11,
    "<b>3   Film both points.</b> Show A and B with the floor around them in both clips. Use the same entrance both times. Log its clear width in cm if you can.",
    sz=16.3,
    ld=21,
)
y = tip(
    y + 11,
    "Steps on the route?",
    "Count every rise, including the last one onto the landing. Measure a riser vertically in cm. Record both numbers separately from A–B.",
    "blue",
    15.8,
    20.2,
)
end(4, y)


# Project one illustrative corridor at three points along the same quarter circle.
def turn_view(x, y, w, h, degrees):
    c.saveState()
    clip = c.beginPath()
    clip.roundRect(x, H - y - h, w, h, 7)
    c.clipPath(clip, stroke=0, fill=0)
    yaw = math.radians(degrees)
    sx, cz = math.sin(yaw), math.cos(yaw)
    cx, z0 = 1.5 * (1 - cz), 1.5 * sx
    f = w * 0.36
    horizon = y + 0.42 * h
    box(x, y, w, h, "#E5F1F5")
    box(x, horizon, w, h, "#B6C5CF")

    def point(a, z, height):
        return ((a - cx) * cz - (z - z0) * sx, (a - cx) * sx + (z - z0) * cz, 1.4 - height)

    def project(vertices, colour):
        # Clip against the camera plane before projection.
        out = []
        for p, q in zip(vertices, vertices[1:] + vertices[:1]):
            if p[1] >= 0.12:
                out.append(p)
            if (p[1] >= 0.12) != (q[1] >= 0.12):
                frac = (0.12 - p[1]) / (q[1] - p[1])
                out.append(tuple(u + frac * (v - u) for u, v in zip(p, q)))
        if len(out) >= 3:
            poly([(x + w / 2 + f * u / v, horizon + f * a / v) for u, v, a in out], colour)

    def wall(u, v, colour, low=0, high=3):
        project([point(*u, low), point(*v, low), point(*v, high), point(*u, high)], colour)

    def stripe(a, b, r, s):
        project(
            [
                point(a, b, 0),
                point(r, s, 0),
                point(r + 0.018, s + 0.018, 0),
                point(a + 0.018, b + 0.018, 0),
            ],
            "#E6EDF1",
        )

    for j in range(1, 9):
        stripe(j, -1, j, 4)
    for j in range(1, 4):
        stripe(-2, j, 9, j)
    wall((8, 0.65), (8, 3.2), "#A7C2D0")
    wall((8, 1.2), (8, 2.65), "#3D6175", 0, 2.4)
    wall((-1.2, 3.2), (8, 3.2), "#E5E8E7")
    wall((-1.2, 3.2), (8, 3.2), "#667D89", 0, 0.1)
    wall((-0.58, 3.2), (0.1, 3.2), "#ABC3D3", 0.22, 2.5)
    wall((2.72, 3.2), (3.59, 3.2), "#723E21", 0, 2.28)
    wall((2.80, 3.2), (3.51, 3.2), "#D87425", 0, 2.20)
    wall((3.32, 3.2), (3.39, 3.2), ink, 0.90, 1.21)
    wall((2.91, 3.2), (3.4, 3.2), ink, 2.36, 2.57)
    wall((5.45, 3.2), (6.72, 3.2), "#8DA6B4", 0.65, 2.30)
    wall((5.56, 3.2), (6.61, 3.2), "#C9DEE7", 0.75, 2.20)
    wall((-1.2, -1), (-1.2, 3.2), "#99B2C2")
    wall((-1.2, -1), (-1.2, 3.2), "#5A748A", 0, 0.1)
    wall((0.95, 0.65), (8, 0.65), "#CADBE4")
    wall((0.95, 0.65), (8, 0.65), "#7C96A8", 0, 0.11)
    wall((0.95, -1), (0.95, 0.65), "#93AFC4")
    wall((0.95, -1), (0.95, 0.65), "#526E80", 0, 0.12)
    c.restoreState()
    c.setLineWidth(1.8)
    c.setStrokeColor(col(ink))
    c.roundRect(x, H - y - h, w, h, 7, fill=0, stroke=1)


def facing(x, y, angle, n, length=27):
    # Screen angle, clockwise from the right.
    def ray(a, distance):
        return x + distance * math.cos(math.radians(a)), y + distance * math.sin(math.radians(a))

    poly([(x, y), *[ray(angle + a, length + 2) for a in range(-54, 55, 9)]], "#B9E4DA")
    arrow(x, y, *ray(angle, length), teal, 2.4, 4.6)
    mark(x, y, str(n), blue, 9.8)


start(5, "Round a 90° corner", "BOTH CLIPS    •    KEEP RECORDING")
txt(
    87,
    "Walk about <b>0.5 m per second</b>. Slow down for the turn. Take 3–4 seconds for the arc. This is a right turn. Reverse it for a left turn.",
    sz=16.3,
    ld=21,
)
box(M, 164, U, 173, light, r=8)
path([(43, 324), (43, 192), (386, 192)], gray, 3)
path([(129, 324), (129, 294), (386, 294)], gray, 3)
seg(199, 192, 234, 192, "#D87425", 7)
label(216, 169, "Door", 14, "Bold", gold, "center")
path([(91, 324), (91, 320), (91, 287, 118, 260, 151, 260), (250, 260)], blue, 3.6)
head(220, 260, 0, blue, 6)
facing(91, 320, -90, 1, 26)
facing(108.6, 277.6, -45, 2, 26)
facing(151, 260, 0, 3, 30)
seg(277, 220, 299, 220, blue, 3)
label(307, 212, "Walk", 14.4, "Bold", blue)
arrow(277, 255, 300, 255, teal, 2.3, 5)
label(307, 247, "Aim", 14.4, "Bold", teal)
label(249, 308, "Example from above", 13.3, "Semi", muted, "center")
for i, (deg, heading, bodytext) in enumerate(
    [
        (
            0,
            "1   Before the bend",
            "Start 1–2 m before the corner. Keep the door and the floor edge in view.",
        ),
        (
            45,
            "2   Halfway through",
            "Take short steps in a curve. Turn your torso with your feet. See both walls.",
        ),
        (
            90,
            "3   After the bend",
            "Face down the new passage. Walk another 2–3 m. Let the door leave the frame naturally.",
        ),
    ]
):
    yy = 354 + i * 108
    turn_view(23, yy + 2, 151, 85, deg)
    label(188, yy, heading, 16.6, "Bold", ink)
    txt(yy + 23, bodytext, 188, 221, 15.2, 18.5)
y = txt(
    674,
    "Watch the orange door move from right to left. Any fixed feature can do the same job.",
    sz=15,
    ld=19.1,
    color=muted,
)
end(5, y)


start(6, "Turn back at a dead end", "BOTH CLIPS    •    U-TURNS AND BRANCHES")
txt(
    87,
    "<b>Allow 6–8 seconds.</b> Start the U-turn while you still have room. Keep the phone level across both hands. Walk forward the whole time.",
    sz=16.5,
    ld=21.5,
)
box(M, 166, U, 200, light, r=8)
path([(42, 343), (42, 182), (214, 182), (214, 343)], gray, 3)
seg(44, 211, 44, 244, "#D87425", 6)
path([(81, 341), (81, 275), (81, 212, 176, 212, 176, 275), (176, 341)], blue, 3.5)
head(176, 337, 90, blue, 6)
facing(81, 294, -90, 1, 35)
facing(128.5, 228, 0, 2, 34)
facing(176, 294, 90, 3, 31)
label(118, 189, "End wall", 13, "Semi", muted, "center")
label(81, 346, "Out", 12.5, "Bold", blue, "center")
label(176, 346, "Back", 12.5, "Bold", blue, "center")
for j, (a, b) in enumerate(
    [
        ("1   Approach", "Keep a door or wall edge in view."),
        ("2   Halfway", "Face across the width of the passage."),
        ("3   Return", "See the way back. Stay on open floor."),
    ]
):
    yy = 174 + 63 * j
    label(231, yy, a, 15.4, "Bold", ink)
    txt(yy + 20, b, 231, 167, 14.7, 18)
y = txt(
    380,
    "If the end is tight, turn earlier at the wider spot. At steps, turn only on a flat landing. Never back down the stairs.",
    sz=16.4,
    ld=21,
)
seg(M, 457, B, 457, line, 1)
label(M, 470, "At a side passage", 20, "Bold", ink)
box(M, 504, 166, 132, green, r=8)
path([(32, 573), (72, 573), (72, 513), (132, 513), (132, 573), (178, 573)], gray, 2.4)
seg(32, 624, 178, 624, gray, 2.4)
path(
    [
        (33, 601),
        (74, 601),
        (93, 601, 92, 591, 92, 576),
        (92, 544),
        (92, 524, 112, 524, 112, 544),
        (112, 578),
        (112, 599, 120, 601, 138, 601),
        (177, 601),
    ],
    teal,
    3.2,
)
for a, b, direction in [(54, 601, 0), (92, 559, -90), (112, 559, 90), (159, 601, 0)]:
    head(a, b, direction, teal, 4.8)
dot(102, 600, 5, white, teal, 2)
y = txt(
    501,
    "Pick a junction landmark. Take the branch to its end and back to that landmark. Rejoin the original path.",
    204,
    206,
    15.7,
    20.4,
)
y = tip(
    max(646, y + 8),
    "Lost the view?",
    "Repeat from the last clear view. If recording stopped, overlap 3–5 m.",
    "amber",
    15.7,
    19.6,
)
end(6, y)


def auditorium(x, y, second=False):
    box(x, y, 185, 217, light, r=9)
    label(
        x + 92.5, y + 9, "2   Open aisles" if second else "1   Perimeter", 15, "Bold", ink, "center"
    )
    x += 10
    y += 34
    path(
        [
            (32 + x, y + 134),
            (x, y + 134),
            (x, y),
            (x + 165, y),
            (x + 165, y + 134),
            (x + 58, y + 134),
        ],
        gray,
        2.2,
    )
    box(x + 38, y + 1, 89, 22, "#C1D8EA", r=3)
    label(x + 82.5, y + 4, "Front", 12.5, "Bold", ink, "center")
    for j in range(3):
        seatbank(x + 23 + 47 * j, y + 50, 26, 55, 4)
    if not second:
        path(
            [
                (x + 44, y + 161),
                (x + 44, y + 123),
                (x + 44, y + 112, x + 13, y + 126, x + 13, y + 103),
                (x + 13, y + 51),
                (x + 13, y + 37, x + 19, y + 34, x + 34, y + 34),
                (x + 136, y + 34),
                (x + 151, y + 34, x + 153, y + 39, x + 153, y + 53),
                (x + 153, y + 103),
                (x + 153, y + 116, x + 144, y + 118, x + 136, y + 118),
                (x + 60, y + 118),
            ],
            blue,
            3,
        )
        for a, b, ang in [
            (44, 141, -90),
            (13, 70, -90),
            (90, 34, 0),
            (153, 84, 90),
            (99, 118, 180),
        ]:
            head(x + a, y + b, ang, blue, 5.3)
    else:
        path(
            [
                (x + 60, y + 118),
                (x + 60, y + 51),
                (x + 60, y + 31, x + 107, y + 31, x + 107, y + 51),
                (x + 107, y + 103),
                (x + 107, y + 117, x + 100, y + 122, x + 91, y + 122),
                (x + 66, y + 122),
                (x + 48, y + 122, x + 44, y + 126, x + 44, y + 143),
                (x + 44, y + 163),
            ],
            teal,
            3,
        )
        for a, b, ang in [(60, 70, -90), (84, 36, 0), (107, 80, 90), (81, 122, 180), (44, 145, 90)]:
            head(x + a, y + b, ang, teal, 5.3)
    dot(x + 60, y + 118, 5.4, "#DB7815", white, 1.5)
    dot(x + 44, y + 163, 5.5, white, teal if second else blue, 2.5)
    label(x + 58, y + 155, "Home", 13, "Bold", ink)


start(7, "Clip 1   Auditorium", "3–24 MIN    •    RECONSTRUCTION QUALITY")
y = txt(
    89,
    "<b>Start at Home.</b> Hold for 3 seconds. Walk straight in. If there are steps, include the treads, wall edge and door. Keep recording.",
)
auditorium(23, 170)
auditorium(224, 170, True)
y = txt(
    395,
    "Rear entry shown. Mirror if needed. The orange dot is the same row end in both drawings. Keep filming.",
    sz=15.3,
    ld=19.6,
    color=muted,
)
y = item(
    y + 13,
    1,
    "<b>By 13 min.</b> Go up the left side, cross in front of the stage and return on the right. Follow the back row to the orange dot.",
)
y = item(
    y,
    2,
    "<b>By 21.</b> From that row end, take an aisle to the front. Cross to the next open aisle and return. If blocked, turn on the flat and return the way you came.",
)
y = item(
    y,
    3,
    "<b>By 24.</b> Follow the back row to the same door. Exit, turn on the flat and finish at Home facing in (page 8).",
)
end(7, y)


def crossing(x, t, first):
    colour = blue if first else teal
    box(x, t, 186, 238, light if first else green, r=8)
    label(
        x + 93, t + 10, "End of clip 1" if first else "Start of clip 2", 15.4, "Bold", ink, "center"
    )
    label(x + 26, t + 44, "Hall", 14.2, "Semi", ink)
    seg(x + 12, t + 95, x + 72, t + 95, gray, 3)
    seg(x + 114, t + 95, x + 174, t + 95, gray, 3)
    seg(x + 72, t + 95, x + 72, t + 79, gray, 2)
    seg(x + 114, t + 95, x + 114, t + 79, gray, 2)
    label(x + 126, t + 78, "Door", 12.6, "Semi", muted)
    for j in range(6):
        seg(x + 68, t + 101 + 5 * j, x + 118, t + 101 + 5 * j, line, 1.5)
    label(x + 128, t + 106, "Steps", 12.6, "Semi", muted)
    label(x + 17, t + 214, "Flat lobby", 13, "Semi", muted)
    if first:
        path(
            [
                (x + 91, t + 44),
                (x + 91, t + 132),
                (x + 91, t + 149, x + 56, t + 146, x + 56, t + 175),
                (x + 56, t + 222, x + 96, t + 222, x + 96, t + 173),
            ],
            colour,
            3.4,
        )
        for a, b, deg in [(91, 71, 90), (91, 114, 90), (59, 161, 112), (75, 210, 0)]:
            head(x + a, t + b, deg, colour, 5.4)
        arrow(x + 96, t + 172, x + 96, t + 144, teal, 2.3, 4.4)
    else:
        path(
            [
                (x + 96, t + 173),
                (x + 96, t + 147, x + 83, t + 151, x + 83, t + 134),
                (x + 83, t + 62),
                (x + 83, t + 35, x + 106, t + 35, x + 106, t + 62),
                (x + 106, t + 137),
                (x + 106, t + 153, x + 90, t + 156, x + 58, t + 156),
                (x + 21, t + 156),
            ],
            colour,
            3.4,
        )
        for a, b, deg in [
            (83, 77, -90),
            (94, 42, 0),
            (106, 78, 90),
            (106, 128, 90),
            (38, 156, 180),
        ]:
            head(x + a, t + b, deg, colour, 5.1)
        label(x + 15, t + 168, "To passage", 12, "Bold", teal)
    dot(x + 96, t + 173, 6, white, colour, 2.7)
    label(x + 107, t + 166, "Home", 14.2, "Bold", colour)


start(8, "Where the clips meet", "AT HOME    •    SAME SPOT, SAME DIRECTION", teal)
txt(
    88,
    "At Home, face <b>into the hall</b>. Line up the same doorpost in both shots. If possible, keep the door open to the same angle.",
    sz=16.7,
    ld=21.5,
)
crossing(22, 166, True)
crossing(224, 166, False)
y = txt(
    413,
    "Example with steps. Use the confirmed entrance and turn only on level ground.",
    sz=15,
    ld=19.5,
    color=muted,
)
y = item(
    y + 13,
    1,
    "<b>Coming out.</b> Clear the doorway and steps. Make a wide U-turn on the flat. Finish at Home facing back into the hall.",
    blue,
    16.3,
    20.6,
)
y = item(
    y,
    2,
    "<b>At Home.</b> Hold for 3 seconds. Stop. Check clip 1 saved. Start clip 2 on the same view and hold for 3 seconds.",
    blue,
    16.3,
    20.6,
)
y = item(
    y,
    3,
    "<b>Going back in.</b> Repeat the approach. Walk 3–5 m inside the hall if clear. Turn in an arc, walk out and continue into the lobby.",
    teal,
    16.3,
    20.6,
)
y = txt(y + 1, "One take? Log the time at Home. Repeat the crossing.", sz=15, ld=19.3, color=muted)
end(8, y)


start(9, "Clip 2   Outer passages", "24–33 MIN    •    SEARCH AND NAVIGATION", teal)
y = txt(
    89,
    "<b>Continue clip 2 from page 8.</b> Once you are back on the flat lobby floor, head towards the wooden doors. Do not turn on the steps.",
    sz=16.9,
    ld=22,
)
t = 168
box(M, t, U, 184, green, r=9)
# The common crossing is drawn twice, with space between the arrows so both directions are legible.
path(
    [
        (50, t + 155),
        (50, t + 90),
        (192, t + 90),
        (192, t + 20),
        (354, t + 20),
        (354, t + 90),
        (380, t + 90),
        (380, t + 155),
        (50, t + 155),
    ],
    gray,
    2.4,
)
seg(192, t + 90, 215, t + 90, gray, 2.4)
seg(252, t + 90, 354, t + 90, gray, 2.4)
label(304, t + 33, "Hall", 15.3, "Bold", ink, "center")
label(283, t + 62, "Entry", 13.7, "Bold", ink)
seg(274, t + 71, 254, t + 86, ink, 1)
path(
    [
        (222, t + 118),
        (222, t + 59),
        (222, t + 29, 245, t + 29, 245, t + 59),
        (245, t + 96),
        (245, t + 108, 236, t + 109, 217, t + 109),
        (91, t + 109),
        (60, t + 109, 60, t + 135, 91, t + 135),
        (340, t + 135),
        (371, t + 135, 371, t + 109, 340, t + 109),
        (274, t + 109),
        (253, t + 109, 249, t + 119, 223, t + 119),
    ],
    teal,
    3.2,
)
for a, b, angle in [
    (222, 79, -90),
    (245, 82, 90),
    (136, 109, 180),
    (173, 135, 0),
    (307, 135, 0),
    (301, 109, 180),
]:
    head(a, t + b, angle, teal, 5.4)
dot(222, t + 119, 5.5, white, teal, 2.2)
label(63, t + 65, "Wooden doors", 14.4, "Bold", ink)
label(294, t + 160, "Blue counter", 14, "Bold", ink)
label(222, t + 159, "Home", 14.3, "Bold", ink, "center")
seg(222, t + 151, 222, t + 127, ink, 1)
y = txt(
    t + 193,
    "Facing the steps, the wooden doors are on your left. Coming down, turn right on flat ground.",
    sz=15,
    ld=19.4,
    color=muted,
)
y = item(
    y + 12,
    1,
    "<b>Wooden doors.</b> Turn before the end wall and retrace your path. Pass Home towards the blue counter.",
    teal,
    16.5,
    21.4,
)
y = item(
    y,
    2,
    "<b>Counter and lifts.</b> Round the counter on the clear side. Include the lift doors. Hold 2 seconds on each sign with its doorway.",
    teal,
    16.5,
    21.4,
)
y = item(
    y,
    3,
    "<b>Return.</b> Walk back to Home. Face the hall, hold 3 seconds, stop and check the file.",
    teal,
    16.5,
    21.4,
)
y = tip(
    y,
    "If the corridor loops,",
    "follow it to Home. Keep a wall edge in view near windows. If someone blocks the shot, redo that stretch once clear.",
    "green",
    15.7,
    20,
)
end(9, y)


start(10, "Siddhant’s notes", "WHILE FILMING    •    DO THIS ON THE SECOND PHONE", teal)
y = txt(
    88,
    "Stay out of frame on turns. Call 13, 21, 24, 33 and 37 minutes. Use <b>one slot timer</b> to log clip starts, signs and repeats. Identify the 10-second test.",
    sz=16.6,
    ld=21.5,
)
t = 170
# Recognise the two adjacent signs without inventing a floor plan.
box(M, t, U, 180, light, r=9)
box(58, t + 39, 69, 91, "#0B513F", r=4)
label(92, t + 43, "3", 57, "Bold", "#ECF8CA", "center")
label(92, t + 105, "FLOOR", 13.8, "Bold", "#ECF8CA", "center")
box(183, t + 25, 112, 119, "#D9EFCE", "#956457", r=2, lw=2)
seg(196, t + 39, 282, t + 39, "#A26759", 3)
label(239, t + 66, "Wall", 15, "Semi", teal, "center")
label(239, t + 85, "diagram", 15, "Semi", teal, "center")
for xx, sx in [(171, 1), (307, -1)]:
    for yy, sy in [(t + 15, 1), (t + 154, -1)]:
        path([(xx + 15 * sx, yy), (xx, yy), (xx, yy + 15 * sy)], blue, 3)
label(336, t + 66, "All four", 14, "Bold", blue, "center")
label(341, t + 85, "corners", 14, "Bold", blue, "center")
label(91, t + 142, "By the lifts", 13.4, "Semi", muted, "center")
y = txt(
    t + 196,
    "<b>1   Beside the lifts.</b> Find the pale-green diagram next to the green 3 FLOOR sign. If allowed, photograph it straight on, with all four corners and text sharp.",
    sz=16.6,
    ld=21.2,
)
y = tip(
    y + 10,
    "Example note",
    "24:10 start clip 2. 25:30 wooden doors on left when facing steps. Log each official name, its entrance and the direction you walked.",
    "green",
    15.9,
    20.2,
)
y = txt(
    y + 13,
    "<b>2   One more landmark.</b> Choose point C away from A and B on the same level. Record the exact corner, such as the base of a lift frame.",
    sz=16.6,
    ld=21.2,
)
y = txt(
    y + 10,
    "Include C in the video. Measure B to C in cm if possible as a separate check. Photograph A, B and C with their surroundings. No markers needed.",
    sz=16.6,
    ld=21.2,
)
end(10, y)

start(11, "Check before you leave", "33–37 MIN    •    STOP EARLY WHEN READY", gold)
y = txt(
    87,
    "Check the two saved walks. If you kept one video rolling, note the time you returned to Home.",
    sz=17,
    ld=22,
)
for i, (cap, xx) in enumerate([("Clip 1 ends", 23), ("Clip 2 starts", 224)]):
    c.saveState()
    c.translate(xx + 10, H - 145)
    c.scale(0.45, 0.5)
    c.translate(-M, -(H - 172))
    lobby_view(172)
    c.restoreState()
    label(xx + 92, 236, cap, 14.4, "Bold", ink, "center")
y = txt(
    264,
    "Can you recognise the same doorway and the same detail beside it in both clips?",
    sz=16.7,
    ld=21.5,
    font="Semi",
)
y = item(
    y + 11,
    1,
    "<b>Replay key moments.</b> Check the seats, signs, A and B, hardest turn, steps and passage ends. Look for gaps, blur or a blocked view.",
    gold,
    16.2,
    21,
)
y = item(
    y,
    2,
    "<b>If a join is weak,</b> film an extra pass from 3–5 m before the gap to 3–5 m beyond it. Include the same fixed details. Keep every original.",
    gold,
    16.2,
    21,
)
y = item(
    y,
    3,
    "<b>Stop by minute 37.</b> Report back on floor 2 as directed. Confirm the deadline and demo format. Process on our hardware after check-out.",
    gold,
    16.2,
    21,
)
y = tip(
    y,
    "Handover.",
    "Include lens height, A–B and C, step count and riser height if used, diagram photo if allowed, signs, clip order and retakes.",
    "blue",
    16.2,
    20.7,
)
y = txt(
    y + 11,
    "Copy by USB to the laptop and SSD. Keep all originals on the phone. No renaming, trimming or chat compression.",
    sz=16.3,
    ld=21,
)
end(11, y)
c.save()
