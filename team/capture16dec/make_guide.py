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
    label(M, 741, "Abhinav Pullela . mcarkade", 12.3, "Semi", muted)
    if num > 1:
        label(300, 740, "Slot plan", 13.4, "Bold", blue, "center")
        link(1, 248, 729, 100, 38)
    label(B, 740, f"{num} of 9", 13.2, "Semi", muted, "right")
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
    89,
    "<b>Report from 8:45 am, opposite DSSE.</b> Earlier arrivals get earlier slots. Try to report before 2 pm.",
)
for i, (a, b) in enumerate(
    [("Floor 2", "Check in"), ("Floor 3", "Film both areas"), ("Floor 2", "Check out")]
):
    x = 76 + i * 140
    label(x, 150, a, 19, "Bold", blue, "center")
    label(x, 175, b, 14.3, "Semi", body, "center")
    if i < 2:
        arrow(x + 49, 161, x + 91, 161, teal, 2, 5)
txt(
    207,
    "Yesterday’s group used these floors. Follow the slot card. Film only where permitted.",
    sz=15.5,
    ld=20,
    color=muted,
)
y = tip(
    259,
    "Under 40 min for both areas.",
    "Start the timer on the signal or when you reach the hall. Count pauses. Stop by minute 37.",
    "amber",
)
rows = [
    ("Before slot", "Set the camera", 2),
    ("Framing", "Where to point the lens", 3),
    ("0–3 min", "Pick Home and measure", 4),
    ("All turns", "How to turn and recover", 5),
    ("3–24 min", "Clip 1    Auditorium", 6),
    ("24–33 min", "Clip 2    Outer passages", 7),
    ("All clips", "Siddhant’s notes", 8),
    ("33–37 min", "Check both clips and leave", 9),
]
y += 14
for t, s, n in rows:
    seg(M, y, B, y, line, 0.85)
    label(M + 1, y + 8, t, 15.2, "Bold", blue)
    label(M + 94, y + 8, s, 16.2, "Semi", ink, limit=255)
    label(B - 15, y + 8, str(n), 15.5, "Bold", muted, "right")
    path([(B - 7, y + 11), (B - 2, y + 16), (B - 7, y + 21)], blue, 1.8)
    link(n, M, y, U, 33)
    y += 33
seg(M, y, B, y, line, 0.85)
y = txt(y + 10, "<b>Abhinav films.</b> Siddhant times and logs the walks.", sz=16.2, ld=20)
y = txt(
    y + 7,
    "<b>Bring</b> IDs, passes, slot card, phones, tape measure, laptops, chargers, power bank, data cables and SSD.",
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
    "Record with one phone and one lens. Avoid zooming or tapping the screen mid-walk.",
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
    "First 10 seconds.",
    "Check the timer and film a doorway crossing. Replay it. Slow down for blur. If glare hides the sign, change your angle and repeat.",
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
    "<b>Home</b> is the start of both walks. Pick a floor seam 3–5 m outside the main door, or as far back as space allows. Stand here facing into the hall.",
    sz=16.7,
    ld=21.8,
)
t = 172
box(M, t, U, 170, light, r=9)
box(138, t + 8, 156, 38, "#C9DDED", r=4)
label(216, t + 12, "Auditorium", 15.8, "Bold", ink, "center")
seg(39, t + 46, 183, t + 46, ink, 3)
seg(249, t + 46, 393, t + 46, ink, 3)
seg(183, t + 46, 183, t + 35, ink, 2)
seg(249, t + 46, 249, t + 35, ink, 2)
poly([(216, t + 132), (105, t + 51), (328, t + 51)], "#C5E9DB")
seg(216, t + 132, 216, t + 49, teal, 2.2)
head(216, t + 53, -90, teal, 6)
label(226, t + 87, "Face in", 14, "Bold", teal)
for xx, ch in [(105, "A"), (328, "B")]:
    seg(xx, t + 47, xx, t + 15, gray, 2)
    mark(xx, t + 50, ch, blue, 11.5)
arrow(117, t + 70, 316, t + 70, blue, 1.8, 4, True)
box(160, t + 61, 112, 20, white, r=3)
label(216, t + 63, "Measure A to B", 13.4, "Bold", blue, "center")
dot(216, t + 133, 6, white, teal, 2.8)
label(216, t + 145, "Home", 14, "Bold", teal, "center")
label(35, t + 143, "Example", 12.6, "Semi", muted)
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
    "<b>2   Two fixed points.</b> Pick two identifiable corners at floor level. On level ground, use the tape measure for a 3–6 m span within its reach. Record both endpoints and the length with units.",
    sz=16.3,
    ld=21,
)
y = txt(
    y + 11,
    "<b>3   Show both points.</b> If possible, show A and B together at Home. If they are elsewhere, film each clearly as you walk between them. Take a reference photo if allowed.",
    sz=16.3,
    ld=21,
)
y = tip(
    y + 11,
    "Tight space?",
    "Measure the clear width of the main doorway as a backup. Find a longer pair in the corridor for AR. Leave the floor unmarked.",
    "blue",
    15.8,
    20.2,
)
end(4, y)


# Views that retain features while the phone moves.
def view(x, y, w, h, good=True):
    box(x, y, w, h, "#DCE8EF", r=7)
    if good:
        poly(
            [
                (x, y + 10),
                (x + w * 0.32, y + h * 0.31),
                (x + w * 0.32, y + h * 0.68),
                (x, y + h * 0.88),
            ],
            "#BED2E0",
        )
        poly(
            [
                (x + w * 0.32, y + h * 0.68),
                (x + w * 0.68, y + h * 0.68),
                (x + w, y + h * 0.92),
                (x + w, y + h - 6),
                (x + w - 6, y + h),
                (x + 6, y + h),
                (x, y + h - 6),
                (x, y + h * 0.88),
            ],
            "#91ADBF",
        )
        box(x + w * 0.35, y + h * 0.25, w * 0.3, h * 0.48, ink)
        box(x + w * 0.38, y + h * 0.28, w * 0.24, h * 0.45, "#6E91AB")
        seg(x + w * 0.50, y + h * 0.29, x + w * 0.50, y + h * 0.72, ink, 1.6)
        box(x + w * 0.385, y + h * 0.11, w * 0.23, h * 0.1, blue)
        for i in range(3):
            yy = y + h * (0.46 + i * 0.13)
            xx = x + w * (0.68 + i * 0.055)
            box(xx, yy, w * 0.13, h * 0.16, "#47757B", r=3)
            seg(xx, yy + h * 0.12, xx + w * 0.13, yy + h * 0.12, ink, 1.8)
        seg(x + 4, y + h * 0.86, x + w * 0.34, y + h * 0.7, white, 2.1)
    else:
        box(x + 1, y + 1, w - 2, h - 2, "#D6D6D0", r=7)
        seg(x + w * 0.8, y + 2, x + w * 0.8, y + h - 2, "#B6B7B1", 1.6)
        dot(x + w * 0.5, y + h * 0.5, 16, white)
        for k in [-1, 1]:
            seg(
                x + w * 0.5 - 6, y + h * 0.5 - 6 * k, x + w * 0.5 + 6, y + h * 0.5 + 6 * k, red, 2.8
            )
    c.setStrokeColor(col(ink))
    c.setLineWidth(2.4)
    c.roundRect(x, H - y - h, w, h, 7, stroke=1, fill=0)


start(5, "Keep the view connected", "BOTH CLIPS    •    WALKING AND TURNS")
y = txt(
    89,
    "Walk about <b>half a metre per second</b>. Keep the floor edge and a landmark in view. Slow down in dim light. Film glass at an angle.",
)
view(23, 168, 185, 101)
view(224, 168, 185, 101, False)
label(115, 278, "Door + floor + seats", 14.5, "Bold", teal, "center")
label(316, 278, "Blank wall. Repeat.", 14.5, "Bold", red, "center")
y = txt(
    309,
    "Turn with your whole body. Keep the door frame or row end visible until the next landmark enters view. Keep elbows close to your sides.",
    sz=16.8,
    ld=22,
)
t = 394
box(M, t, 186, 122, light, r=9)
box(224, t, 186, 122, light, r=9)
path([(46, t + 104), (46, t + 18), (186, t + 18)], gray, 3)
path([(118, t + 104), (118, t + 72), (186, t + 72)], gray, 3)
path([(79, t + 102), (79, t + 78), (79, t + 47, 95, t + 44, 124, t + 44), (182, t + 44)], blue, 4)
head(79, t + 85, -90, blue, 6)
head(100, t + 47, -19, blue, 6)
head(176, t + 44, 0, blue, 6.5)
path([(254, t + 103), (254, t + 17), (379, t + 17), (379, t + 103)], gray, 3)
path(
    [(284, t + 103), (284, t + 76), (284, t + 28, 348, t + 28, 348, t + 76), (348, t + 102)],
    teal,
    4,
)
head(284, t + 88, -90, teal)
head(317, t + 40, 0, teal)
head(348, t + 98, 90, teal)
label(115, t + 130, "90° in 3–4 seconds", 14.6, "Bold", blue, "center")
label(317, t + 130, "U-turn in 6–8 seconds", 14.4, "Bold", teal, "center")
y = txt(
    t + 160,
    "Start the U-turn before the end wall. Walk forward on the return. If someone blocks the view, let them pass and repeat that stretch.",
    sz=16.4,
    ld=21,
)
y = tip(
    y + 11,
    "Lost the view?",
    "Go back to the last clear landmark. Walk the bend again in a wider arc. If recording stopped, restart there with a 3–5 m overlap.",
    "amber",
    16.1,
    20.7,
)
end(5, y)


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


start(6, "Clip 1   Auditorium", "3–24 MIN    •    RECONSTRUCTION QUALITY")
y = txt(
    89,
    "At <b>Home</b>, face the door straight on. Use the same door for both clips. If the left side is blocked, mirror the drawing and take the open side.",
)
auditorium(23, 170)
auditorium(224, 170, True)
y = txt(
    395,
    "Example. Turn left after entering. Walk clockwise. At the orange dot, go up the aisle without stopping.",
    sz=15.3,
    ld=19.6,
    color=muted,
)
y = item(
    y + 13,
    1,
    "<b>By minute 13.</b> Record 3 seconds at Home. Follow the perimeter, aiming inward. Show the stage edge, side walls, corners and doors.",
)
y = item(
    y,
    2,
    "<b>By 21.</b> Walk one aisle towards the stage, cross in front and take another back. Show both sides of the seats. Only one aisle? Walk it both ways.",
)
y = item(
    y,
    3,
    "<b>By 24.</b> Walk out the same door. Turn in an arc to face in at Home. Hold 3 seconds, then stop. Check that clip 1 saved.",
)
end(6, y)

start(7, "Clip 2   Outer passages", "24–33 MIN    •    SEARCH AND NAVIGATION", teal)
y = txt(
    89,
    "<b>At Home face in.</b> Record the same view for 3 seconds. Walk 3–5 m inside again. Make a U-turn and walk back out. Keep filming.",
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
label(303, t + 33, "Hall", 15.3, "Bold", ink, "center")
label(283, t + 62, "Same door", 13.7, "Bold", ink)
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
label(63, t + 65, "First end", 14.4, "Bold", ink)
label(315, t + 160, "Other end", 14, "Bold", ink)
label(222, t + 159, "Home", 14.3, "Bold", ink, "center")
seg(222, t + 151, 222, t + 127, ink, 1)
y = txt(
    t + 193,
    "In this example, turn right as you exit. The first end is on the left of the drawing.",
    sz=15,
    ld=19.4,
    color=muted,
)
y = item(
    y + 12,
    1,
    "<b>Cover each branch.</b> First end, turn, pass Home, other end, turn, then Home. Walk each side branch out and back.",
    teal,
    16.5,
    21.4,
)
y = item(
    y,
    2,
    "<b>Show every destination.</b> Frame the sign, door and floor. Hold 2 seconds close enough to read it. For opposite doors, show one each way.",
    teal,
    16.5,
    21.4,
)
y = item(
    y,
    3,
    "<b>Show a detour.</b> Film the way around an obstacle. At Home, face in for 3 seconds. Stop and save.",
    teal,
    16.5,
    21.4,
)
y = tip(
    y,
    "Loop corridor?",
    "Walk the loop back to Home. For one dead end, go out and back once. Skip other floors unless assigned.",
    "green",
    15.7,
    20,
)
end(7, y)


start(8, "Siddhant’s notes", "WHILE FILMING    •    DO THIS ON THE SECOND PHONE", teal)
y = txt(
    88,
    "Stay behind Abhinav. Call 13, 21, 24, 33 and 37 minutes. Use <b>one slot timer</b> to log clip starts, signs and repeats. Identify the 10-second test.",
    sz=16.6,
    ld=21.5,
)
t = 170
box(M, t, U, 185, light, r=9)
label(37, t + 12, "Example only", 13.3, "Bold", muted)
label(273, t + 12, "Hall entrance", 14.6, "Bold", ink, "center")
path(
    [
        (43, t + 56),
        (99, t + 56),
        (99, t + 33),
        (144, t + 33),
        (144, t + 56),
        (248, t + 56),
        (248, t + 31),
    ],
    gray,
    2.5,
)
path([(298, t + 31), (298, t + 56), (391, t + 56)], gray, 2.5)
path(
    [(43, t + 132), (99, t + 132), (99, t + 154), (144, t + 154), (144, t + 132), (391, t + 132)],
    gray,
    2.5,
)
seg(100, t + 55, 143, t + 55, blue, 3.7)
seg(100, t + 132, 143, t + 132, blue, 3.7)
box(199, t + 55, 27, 45, "#728798", r=2)
path(
    [
        (61, t + 80),
        (153, t + 80),
        (182, t + 80, 174, t + 115, 201, t + 115),
        (240, t + 115),
        (274, t + 115, 273, t + 88, 273, t + 70),
    ],
    teal,
    3.4,
)
head(130, t + 80, 0, teal, 6)
head(232, t + 115, 0, teal, 6)
dot(61, t + 80, 5, white, teal, 2)
mark(251, t + 54, "C", teal, 10)
label(122, t + 36, "Door 1", 13.1, "Bold", blue, "center")
label(122, t + 139, "Door 2", 13.1, "Bold", blue, "center")
seg(229, t + 90, 300, t + 102, muted, 1.1)
label(306, t + 95, "Column", 14, "Semi", muted)
label(216, t + 162, "Walking to the right, Door 1 is on your left.", 14.1, "Semi", ink, "center")
y = txt(
    t + 196,
    "<b>1   Names and sides.</b> Save any official list or plan. Sketch the turns and doors. Note which way you faced, then left or right.",
    sz=16.6,
    ld=21.2,
)
y = tip(
    y + 10,
    "Example note",
    "24:10 start clip 2. At 25:30 heading towards the hall, store on left, office opposite. Walked around the column.",
    "green",
    15.9,
    20.2,
)
y = txt(
    y + 13,
    "<b>2   A third point for AR.</b> Use A and B if at least 3 m apart. Choose a different point C along the route. Note the exact spot, such as the base of the left doorpost as you face the hall.",
    sz=16.6,
    ld=21.2,
)
y = txt(
    y + 10,
    "Have Abhinav include C in the walk. If time allows, measure B to C as a check. No printed markers, custom app or AR during capture.",
    sz=16.6,
    ld=21.2,
)
end(8, y)

start(9, "Check before you leave", "33–37 MIN    •    STOP EARLY WHEN READY", gold)
y = txt(
    87,
    "Check the two saved walks. If you kept one video rolling, note the time you returned to Home.",
    sz=17,
    ld=22,
)
for i, (cap, xx) in enumerate([("Clip 1 ends", 23), ("Clip 2 starts", 224)]):
    view(xx + 10, 145, 165, 83)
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
    "<b>Replay key moments.</b> Check the seats, signs, A and B, hardest turn, passage ends and last seconds. Look for gaps, blur or a blocked view.",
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
    "<b>Stop by minute 37.</b> Report back on floor 2 as directed. Save the handover instructions and deadline. Process after check-out.",
    gold,
    16.2,
    21,
)
y = tip(
    y,
    "Handover.",
    "Include lens height, A–B length and endpoints, notes on C, signs, clip order, people, retakes and the latest instructions.",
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
end(9, y)
c.save()
