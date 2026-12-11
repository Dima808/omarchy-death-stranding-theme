"""Generate extra wallpapers for the Chiral Omarchy theme (1920x1200)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["contour.negative_linestyle"] = "solid"
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = sys.argv[1]
W, H = 1920, 1200
BG = "#0b0d0f"
GOLD = "#f2a83b"
CYAN = "#7fd8f2"
MUTED = "#6a747a"
FONT = font_manager.FontProperties(fname="/usr/share/fonts/TTF/JetBrainsMonoNerdFont-Regular.ttf")


def canvas():
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    fig.patch.set_facecolor(BG)
    return fig, ax


def glow(ax, cx, cy, r, color, alpha):
    y, x = np.mgrid[0:H:4, 0:W:4]
    d = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * r * r)))
    rgba = np.zeros(d.shape + (4,))
    rgba[..., :3] = matplotlib.colors.to_rgb(color)
    rgba[..., 3] = d * alpha
    ax.imshow(rgba, extent=(0, W, H, 0), interpolation="bilinear", zorder=0)


def frame(ax, title, status):
    for (x, y, dx, dy) in [(40, 40, 1, 1), (W - 40, 40, -1, 1), (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)]:
        ax.plot([x, x + 40 * dx], [y, y], color=MUTED, lw=1, alpha=0.7)
        ax.plot([x, x], [y, y + 40 * dy], color=MUTED, lw=1, alpha=0.7)
    for gx in range(80, W, 80):
        for gy in range(80, H, 80):
            ax.text(gx, gy, "+", color=MUTED, alpha=0.22, fontsize=7, ha="center", va="center", fontproperties=FONT)
    ax.text(56, H - 82, title, color="#b4b9b8", fontsize=17, fontproperties=FONT, va="center")
    ax.text(56, H - 54, status, color=GOLD, alpha=0.85, fontsize=8.5, fontproperties=FONT, va="center")


def field(seed, n):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:H:3, 0:W:3]
    z = np.zeros_like(x, dtype=float)
    for _ in range(n):
        cx, cy = rng.uniform(-200, W + 200), rng.uniform(-200, H + 200)
        s = rng.uniform(150, 520)
        z += rng.choice([-1, 1]) * rng.uniform(0.5, 1.5) * np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s)))
    return x, y, z


def label(ax, x, y, text, dx=40, dy=-40):
    ax.plot([x + 8, x + dx * 0.4, x + dx * 0.4 + 110], [y - 8, y + dy, y + dy], color=CYAN, lw=0.7, alpha=0.6)
    ax.text(x + dx * 0.4 + 4, y + dy - 10, text, color=CYAN, alpha=0.8, fontsize=7.5, fontproperties=FONT)


def node(ax, x, y):
    ax.scatter([x], [y], s=90, facecolors="none", edgecolors=GOLD, linewidths=1.4, zorder=5)
    ax.scatter([x], [y], s=14, color=GOLD, zorder=6)


def weather_front():
    fig, ax = canvas()
    glow(ax, 1500, 300, 380, CYAN, 0.07)
    glow(ax, 400, 950, 420, GOLD, 0.10)
    x, y, z = field(7, 16)
    ax.contour(x, y, z, levels=34, colors=[MUTED], linewidths=0.6, alpha=0.35)
    ax.contour(x, y, z, levels=[np.percentile(z, 92)], colors=[GOLD], linewidths=1.2, alpha=0.55)
    ax.contour(x, y, z, levels=[np.percentile(z, 6)], colors=[CYAN], linewidths=1.0, alpha=0.4)
    t = np.linspace(0, 1, 400)
    px = 260 + t * 1400
    py = 760 - 320 * t + 90 * np.sin(t * 9)
    ax.plot(px, py, color=GOLD, lw=1.6, alpha=0.9, linestyle=(0, (6, 5)))
    for i, k in enumerate([0, 110, 230, 330, 399]):
        node(ax, px[k], py[k])
        label(ax, px[k], py[k], f"WAYPOINT {i + 1:02d}  //  {np.random.default_rng(k).uniform(100, 900):.2f}")
    frame(ax, "WEATHER FRONT", "PRECIPITATION: RISING   ·   ROUTE: 5 WAYPOINTS   ·   ETA 04:12")
    fig.savefig(f"{OUT}/02-chiral-weather-front.png", facecolor=BG)


def strand():
    fig, ax = canvas()
    glow(ax, W / 2, H / 2, 520, GOLD, 0.08)
    x, y, z = field(21, 10)
    ax.contour(x, y, z, levels=28, colors=[MUTED], linewidths=0.5, alpha=0.22)
    t = np.linspace(-0.1, 1.1, 900)
    bx = t * W
    by = H * 0.62 - t * H * 0.28
    ph = t * np.pi * 7
    amp = 95 * (0.6 + 0.4 * np.sin(t * np.pi))
    a_y = by + amp * np.sin(ph)
    b_y = by + amp * np.sin(ph + np.pi)
    front_a = np.cos(ph) > 0
    ax.plot(bx, b_y, color=CYAN, lw=1.4, alpha=0.55)
    ax.plot(bx, a_y, color=GOLD, lw=2.0, alpha=0.95)
    for k in range(0, len(t), 18):
        ax.plot([bx[k], bx[k]], [a_y[k], b_y[k]], color=GOLD if front_a[k] else CYAN, lw=0.8, alpha=0.35)
    for i, k in enumerate(range(120, 760, 160)):
        node(ax, bx[k], a_y[k])
        label(ax, bx[k], a_y[k], f"STRAND {i + 1:02d}  //  LINKED")
    frame(ax, "STRAND", "BOND INTEGRITY: 98%   ·   CARRIERS: 2   ·   LINK 05/05")
    fig.savefig(f"{OUT}/03-chiral-strand.png", facecolor=BG)


def scanner():
    fig, ax = canvas()
    cx, cy = 1280, 560
    glow(ax, cx, cy, 300, GOLD, 0.12)
    x, y, z = field(42, 14)
    ax.contour(x, y, z, levels=40, colors=[MUTED], linewidths=0.55, alpha=0.3)
    th = np.linspace(0, 2 * np.pi, 600)
    for r in range(60, 560, 55):
        ax.plot(cx + r * np.cos(th), cy + r * np.sin(th), color=GOLD, lw=0.8, alpha=max(0.06, 0.55 - r / 1000))
    for a in np.linspace(0, 2 * np.pi, 24, endpoint=False):
        ax.plot([cx + 40 * np.cos(a), cx + 560 * np.cos(a)], [cy + 40 * np.sin(a), cy + 560 * np.sin(a)],
                color=MUTED, lw=0.5, alpha=0.25)
    sweep = np.linspace(-0.9, -0.35, 60)
    for i in range(len(sweep) - 1):
        a0, a1 = sweep[i], sweep[i + 1]
        ax.fill([cx, cx + 560 * np.cos(a0), cx + 560 * np.cos(a1)], [cy, cy + 560 * np.sin(a0), cy + 560 * np.sin(a1)],
                color=CYAN, alpha=0.004 + i * 0.0028, lw=0)
    ax.plot([cx, cx + 560 * np.cos(sweep[-1])], [cy, cy + 560 * np.sin(sweep[-1])], color=CYAN, lw=1.2, alpha=0.7)
    rng = np.random.default_rng(5)
    for i in range(6):
        r, a = rng.uniform(120, 500), rng.uniform(0, 2 * np.pi)
        px, py = cx + r * np.cos(a), cy + r * np.sin(a)
        node(ax, px, py)
        label(ax, px, py, f"SIGNAL {i + 1:02d}  //  {r:.0f} M")
    node(ax, cx, cy)
    frame(ax, "SCANNER", "MODE: PASSIVE   ·   SIGNALS: 6   ·   RANGE 560 M")
    fig.savefig(f"{OUT}/04-chiral-scanner.png", facecolor=BG)


weather_front()
strand()
scanner()
