"""Generate a blog cover in the site's house style (1600x840, dark navy, teal accent).

usage: python3 tools/make_cover.py <out.png> <motif> "<title line 1>" ["<title line 2>"] --kicker "SERIES · PART 1" --sub "subtitle"
motifs: k8s, network, gateway, monitoring, postgres, plan, namespace, qos, sizing
Needs Pillow (pip install pillow). macOS system fonts are used.
"""
import argparse, math, random
from PIL import Image, ImageDraw, ImageFont

W, H, S = 1600, 840, 2
TEAL, MINT, WHITE, GREY = (120, 192, 168), (160, 214, 196), (255, 255, 255), (150, 170, 190)
BOX, LINE = (30, 74, 80), (60, 86, 104)


def font(size, bold=False):
    name = "Arial Bold.ttf" if bold else "Arial.ttf"
    return ImageFont.truetype(f"/System/Library/Fonts/Supplemental/{name}", size * S)


def mono(size):
    return ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", size * S)


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S))
        self.d = ImageDraw.Draw(self.img)
        for y in range(H * S):
            t = y / (H * S)
            self.d.line([(0, y), (W * S, y)], fill=(int(14 + 6 * t), int(22 + 18 * t), int(40 + 14 * t)))

    def rr(self, box, r=10, **kw):
        self.d.rounded_rectangle([v * S for v in box], radius=r * S, **kw)

    def line(self, pts, fill=LINE, width=2):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S)

    def circle(self, x, y, r, **kw):
        self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], **kw)

    def text(self, xy, s, f, fill, anchor="la"):
        self.d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)

    def hexagon(self, cx, cy, r, fill=None, outline=TEAL, width=3):
        pts = [((cx + r * math.cos(math.radians(60 * i - 30))) * S, (cy + r * math.sin(math.radians(60 * i - 30))) * S) for i in range(6)]
        self.d.polygon(pts, fill=fill, outline=outline, width=width * S)

    def save(self, path):
        self.img.resize((W, H), Image.LANCZOS).save(path, optimize=True)


# ---------- motifs (drawn in the right half, roughly x 960..1500) ----------
def m_k8s(c):
    random.seed(3)
    for r, row in enumerate(range(4)):
        for k in range(4):
            x = 1020 + k * 120 + (60 if r % 2 else 0); y = 250 + r * 104
            c.hexagon(x, y, 52, fill=BOX)
            for i in range(3):
                c.circle(x - 18 + i * 18, y, 6, fill=TEAL if random.random() > .25 else GREY)


def m_namespace(c):
    c.rr((960, 190, 1500, 680), 22, fill=(22, 40, 54), outline=TEAL, width=4)
    c.text((990, 215), "cluster", font(22, True), MINT)
    names = ["test", "dev", "prod"]
    for i, n in enumerate(names):
        x = 990 + i * 172
        c.rr((x, 270, x + 152, 650), 14, fill=BOX, outline=TEAL, width=2)
        c.text((x + 76, 300), n, font(22, True), WHITE, "mm")
        c.rr((x + 16, 330, x + 136, 360), 6, fill=(22, 52, 60))
        c.text((x + 76, 345), "quota", mono(16), MINT, "mm")
        for j in range(6):
            c.circle(x + 46 + (j % 2) * 60, 410 + (j // 2) * 70, 18, fill=TEAL if i != 2 or j < 5 else GREY)


def m_sizing(c):
    # nodes with pods filling capacity bars
    for i in range(4):
        x = 980 + i * 132
        c.rr((x, 230, x + 110, 640), 14, fill=(22, 40, 54), outline=LINE, width=2)
        used = [0.85, 0.6, 0.72, 0.4][i]
        top = 620 - int(370 * used)
        c.rr((x + 12, top, x + 98, 620), 8, fill=BOX, outline=TEAL, width=2)
        for j in range(int(used * 6)):
            c.circle(x + 55, 600 - j * 58, 16, fill=TEAL)
        c.text((x + 55, 662), f"node {i + 1}", font(18), GREY, "mm")
    c.line([(965, 245), (1505, 245)], fill=(200, 96, 96), width=2)
    c.text((1505, 225), "capacity", font(18), (220, 140, 140), "ra")


def m_qos(c):
    labels = [("Guaranteed", 1.0, 1.0), ("Burstable", 0.5, 0.9), ("BestEffort", 0, 0)]
    for i, (n, req, lim) in enumerate(labels):
        x = 975 + i * 180
        c.rr((x, 240, x + 160, 600), 14, fill=(22, 40, 54), outline=LINE, width=2)
        if lim:
            c.rr((x + 20, 580 - int(300 * lim), x + 140, 580), 8, outline=TEAL, width=2)
        if req:
            c.rr((x + 20, 580 - int(300 * req), x + 140, 580), 8, fill=BOX)
        c.circle(x + 80, 540, 22, fill=TEAL)
        c.text((x + 80, 630), n, font(20, True), MINT, "mm")


def m_network(c):
    c.rr((960, 200, 1500, 660), 22, fill=(22, 40, 54), outline=TEAL, width=4)
    c.text((990, 225), "VPC  10.0.0.0/16", mono(22), MINT)
    rows = [("nodes", "10.0.0.0/20", 0.35), ("pods", "10.4.0.0/14", 0.92), ("pods+", "10.8.0.0/16", 0.55), ("services", "10.12.0.0/20", 0.25)]
    for i, (n, cidr, w) in enumerate(rows):
        y = 290 + i * 88
        c.text((990, y + 18), n, font(20, True), WHITE)
        c.rr((1110, y, 1470, y + 44), 8, fill=(30, 50, 66))
        c.rr((1110, y, 1110 + int(360 * w), y + 44), 8, fill=BOX if i != 2 else (40, 90, 80), outline=TEAL, width=2)
        c.text((1120, y + 22), cidr, mono(17), WHITE, "lm")
    c.text((1470, 640), "+ additional pod range", font(18), TEAL, "ra")


def m_gateway(c):
    c.rr((1110, 200, 1350, 260), 12, fill=BOX, outline=TEAL, width=3)
    c.text((1230, 230), "Gateway", font(24, True), WHITE, "mm")
    routes = [(1030, "HTTPRoute"), (1230, "GRPCRoute"), (1430, "HTTPRoute")]
    for x, n in routes:
        c.line([(1230, 260), (x, 380)], fill=TEAL, width=2)
        c.rr((x - 85, 380, x + 85, 436), 12, fill=(22, 52, 60), outline=TEAL, width=2)
        c.text((x, 408), n, font(20, True), MINT, "mm")
        for k, dx in enumerate((-44, 44)):
            c.line([(x, 436), (x + dx, 540)], fill=LINE, width=2)
            c.rr((x + dx - 38, 540, x + dx + 38, 590), 10, fill=(30, 50, 66), outline=LINE, width=2)
            c.text((x + dx, 565), "svc", mono(18), WHITE, "mm")
    c.text((1230, 650), "header match · traffic split · mirroring", font(18), GREY, "mm")


def m_monitoring(c):
    c.rr((960, 210, 1500, 650), 22, fill=(22, 40, 54), outline=LINE, width=2)
    random.seed(9)
    for k, col in enumerate([TEAL, (230, 190, 120), (130, 160, 230)]):
        pts, y = [], 520 - k * 60
        for i in range(22):
            y = max(260, min(620, y + random.randint(-38, 38)))
            pts.append((990 + i * 23, y))
        c.line(pts, fill=col, width=3)
    c.line([(990, 360), (1475, 360)], fill=(200, 96, 96), width=2)
    c.text((1475, 228), "alert threshold", font(16), (220, 140, 140), "ra")


def m_postgres(c):
    # database cylinder + b-tree
    cx, top = 1080, 280
    c.d.ellipse([(cx - 90) * S, (top - 26) * S, (cx + 90) * S, (top + 26) * S], fill=BOX, outline=TEAL, width=3 * S)
    c.d.rectangle([(cx - 90) * S, top * S, (cx + 90) * S, (top + 260) * S], fill=BOX)
    c.line([(cx - 90, top), (cx - 90, top + 260)], fill=TEAL, width=3); c.line([(cx + 90, top), (cx + 90, top + 260)], fill=TEAL, width=3)
    c.d.ellipse([(cx - 90) * S, (top + 234) * S, (cx + 90) * S, (top + 286) * S], fill=BOX, outline=TEAL, width=3 * S)
    for k in range(1, 3):
        c.d.arc([(cx - 90) * S, (top - 26 + k * 86) * S, (cx + 90) * S, (top + 26 + k * 86) * S], 0, 180, fill=TEAL, width=2 * S)
    root = (1360, 260); kids = [(1260, 400), (1460, 400)]; leaves = [(1210, 540), (1310, 540), (1410, 540), (1510, 540)]
    for k in kids: c.line([root, k], fill=TEAL)
    for i, l in enumerate(leaves): c.line([kids[i // 2], l], fill=LINE)
    for (x, y), w in [(root, 90)] + [(k, 80) for k in kids] + [(l, 64) for l in leaves]:
        c.rr((x - w / 2, y - 22, x + w / 2, y + 22), 8, fill=(22, 52, 60), outline=TEAL, width=2)
    c.text((1360, 620), "B-tree index", font(20, True), MINT, "mm")


def m_plan(c):
    nodes = [(1230, 230, "Hash Join", "cost=1204"), (1070, 390, "Seq Scan", "rows=1.2M"), (1390, 390, "Index Scan", "rows=40"), (1070, 550, "Filter", "start_time < 10:00")]
    edges = [(0, 1), (0, 2), (1, 3)]
    for a, b in edges:
        c.line([(nodes[a][0], nodes[a][1] + 34), (nodes[b][0], nodes[b][1] - 34)], fill=TEAL, width=2)
    for i, (x, y, n, sub) in enumerate(nodes):
        bad = n == "Seq Scan"
        c.rr((x - 125, y - 34, x + 125, y + 34), 12, fill=(60, 40, 46) if bad else (22, 52, 60), outline=(200, 96, 96) if bad else TEAL, width=2)
        c.text((x, y - 10), n, font(22, True), WHITE, "mm")
        c.text((x, y + 16), sub, mono(15), (220, 140, 140) if bad else MINT, "mm")
    c.text((1230, 650), "EXPLAIN ANALYZE", mono(22), GREY, "mm")


MOTIFS = dict(k8s=m_k8s, namespace=m_namespace, sizing=m_sizing, qos=m_qos, network=m_network,
              gateway=m_gateway, monitoring=m_monitoring, postgres=m_postgres, plan=m_plan)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("motif", choices=MOTIFS); ap.add_argument("title", nargs="+")
    ap.add_argument("--kicker", default=""); ap.add_argument("--sub", default="")
    a = ap.parse_args()
    c = Canvas()
    MOTIFS[a.motif](c)
    y = 300 if len(a.title) == 1 else 260
    if a.kicker:
        c.text((110, y - 60), a.kicker.upper(), font(22, True), TEAL)
    for i, t in enumerate(a.title):
        c.text((110, y + i * 72), t, font(58, True), WHITE)
    if a.sub:
        c.text((112, y + len(a.title) * 72 + 24), a.sub, font(28), MINT)
    c.text((110, H - 80), "kishansharma.in", font(22, True), GREY)
    c.save(a.out)


if __name__ == "__main__":
    main()
