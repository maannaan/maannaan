#!/usr/bin/env python3
"""
Build cage.svg for the GitHub profile.

Large type. A stack matrix, a small snake that crosses the contribution
grid, flagship projects, and an open-source queue.
"""
import datetime
import html
import json
import os

from profile_config import FLAGSHIPS, FULL_NAME, LOCATION, OSS_QUEUE, ROLE_LINE, STACK
from stack_logos import LOGOS

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DATA = os.path.join(ROOT, "data", "contributions.json")
OUT = os.path.join(ROOT, "cage.svg")

W = 1100
PAD = 22
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# Phosphor terminal, same family as raelsei's dark panes.
BG = "#08090a"
BG2 = "#0e110f"
PANEL = "#101412"
FRAME = "#34403b"
INK = "#d9dedb"
MUTED = "#8f9c97"
VIOLET = "#b6ff3d"
GLOW = "#eaffc2"
HEAT = "#b6ff3d"
RED = "#ff5f56"
YELLOW = "#ffbd2e"
DOT = "#27c93f"


def esc(s):
    return html.escape(str(s))


def led_color(count):
    if count <= 0:
        return "#161a17"
    if count == 1:
        return "#243028"
    if count <= 3:
        return "#3d5c28"
    if count <= 7:
        return "#7dba2f"
    return "#b6ff3d"


def build_grid(days):
    first = datetime.date.fromisoformat(days[0]["date"])
    lead = (first.weekday() + 1) % 7
    grid = []
    col = [None] * lead
    for d in days:
        date = datetime.date.fromisoformat(d["date"])
        weekday = (date.weekday() + 1) % 7
        while len(col) < weekday:
            col.append(None)
        col.append(d)
        if len(col) == 7:
            grid.append(col)
            col = []
    if col:
        while len(col) < 7:
            col.append(None)
        grid.append(col)
    return grid[-53:]


def text(x, y, body, size, fill, anchor="start", weight="400"):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}">{esc(body)}</text>'
    )


def panel(x, y, w, h):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" '
        f'fill="{PANEL}" stroke="{FRAME}"/>'
    )


def logo(x, y, size, path, fill):
    scale = size / 24
    return (
        f'<g transform="translate({x:.2f},{y:.2f}) scale({scale:.5f})" fill="{fill}">'
        f'<path d="{path}"/></g>'
    )


def main():
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    grid = build_grid(data["days"])
    n = len(grid)
    total = data["total_contributions"]
    last_year = data.get("last_year_contributions", total)

    parts = []
    a = parts.append

    # ---- vertical rhythm, large type ----
    title_h = 44
    y = title_h + 14
    boot_h = 132
    boot_y = y
    y = boot_y + boot_h + 16

    cols = 5
    gap = 12
    card_w = (W - PAD * 2 - gap * (cols - 1)) / cols
    card_h = 72
    stack_head = 36
    stack_rows = (len(STACK) + cols - 1) // cols
    stack_h = stack_head + 16 + stack_rows * card_h + (stack_rows - 1) * gap + 16
    stack_y = y
    y = stack_y + stack_h + 16

    cell = 13
    step = cell + 3
    snake_head = 40
    grid_h = 7 * step
    snake_h = snake_head + grid_h + 44
    snake_y = y
    y = snake_y + snake_h + 16

    flag_head = 36
    flag_row = 48
    flag_h = flag_head + 8 + len(FLAGSHIPS) * flag_row + 12
    flag_y = y
    y = flag_y + flag_h + 16

    oss_head = 36
    oss_row = 36
    oss_h = oss_head + 8 + len(OSS_QUEUE) * oss_row + 16
    oss_y = y
    y = oss_y + oss_h + 8
    foot_y = y
    H = foot_y + 36

    a(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{esc(FULL_NAME)} — stack, snake, flagship projects">'
    )
    a(
        "<style>"
        "@keyframes blink { 50% { opacity: 0 } }"
        ".cursor { animation: blink 1.05s step-end infinite }"
        "@keyframes heat { 0%,100% { opacity: 1 } 50% { opacity: .55 } }"
        ".hot { animation: heat 1.4s ease-in-out infinite }"
        "</style>"
    )
    a(
        f'<rect width="100%" height="100%" rx="16" fill="{BG}" stroke="{FRAME}"/>'
    )
    a(f'<rect width="100%" height="{title_h}" rx="16" fill="{BG2}"/>')
    a(f'<rect y="{title_h - 16}" width="100%" height="16" fill="{BG2}"/>')
    for i, col in enumerate((RED, YELLOW, DOT)):
        a(f'<circle cx="{20 + i * 18}" cy="{title_h / 2}" r="6" fill="{col}"/>')
    a(text(W / 2, title_h / 2 + 6, "manan@cage-03: ~/night-shift", 16, MUTED, "middle"))

    # boot
    a(panel(PAD, boot_y, W - PAD * 2, boot_h))
    boot = [
        ("cage-03 login: manan", INK),
        ("POST  proxmox ............... online", VIOLET),
        ("POST  kube-apiserver ........ ready", VIOLET),
        ("POST  otel-collector ........ scraping", VIOLET),
        (f"shift  night  ·  {LOCATION}  ·  {ROLE_LINE}", GLOW),
    ]
    for i, (line, color) in enumerate(boot):
        a(text(PAD + 18, boot_y + 32 + i * 22, line, 16, color))
    a(
        f'<rect class="cursor" x="{PAD + 18 + len(boot[0][0]) * 9.6:.1f}" '
        f'y="{boot_y + 18}" width="9" height="16" fill="{HEAT}"/>'
    )

    # stack matrix
    a(panel(PAD, stack_y, W - PAD * 2, stack_h))
    a(text(PAD + 18, stack_y + 28, "cat ~/stack.matrix", 16, VIOLET))
    a(text(W - PAD - 18, stack_y + 28, f"{len(STACK)} technologies", 15, MUTED, "end"))
    for i, item in enumerate(STACK):
        c = i % cols
        r = i // cols
        x = PAD + 16 + c * (card_w + gap)
        cy = stack_y + stack_head + 8 + r * (card_h + gap)
        a(
            f'<rect x="{x:.1f}" y="{cy:.1f}" width="{card_w - 4:.1f}" height="{card_h - 8}" '
            f'rx="10" fill="{BG}" stroke="{FRAME}"/>'
        )
        a(
            f'<rect x="{x:.1f}" y="{cy:.1f}" width="5" height="{card_h - 8}" '
            f'rx="2" fill="{item["rail"]}"/>'
        )
        visual_h = card_h - 8
        mark_size = 32
        mark = LOGOS.get(item.get("slug", ""))
        if mark:
            a(
                logo(
                    x + 18,
                    cy + (visual_h - mark_size) / 2,
                    mark_size,
                    mark,
                    item["rail"],
                )
            )
        a(text(x + 58, cy + visual_h / 2 + 6, item["name"], 16, INK, "start", "600"))

    # snake game
    a(panel(PAD, snake_y, W - PAD * 2, snake_h))
    a(text(PAD + 18, snake_y + 28, "git log --graph --snake", 16, VIOLET))
    grid_w = n * step
    gx = PAD + 28
    gy = snake_y + snake_head + 8
    # month labels
    seen = set()
    last_lx = -999
    for i, column in enumerate(grid):
        for cell_d in column:
            if not cell_d:
                continue
            date = datetime.date.fromisoformat(cell_d["date"])
            key = (date.year, date.month)
            lx = gx + i * step
            if key not in seen and date.day <= 7 and lx - last_lx > 52:
                seen.add(key)
                last_lx = lx
                a(text(lx, gy - 6, date.strftime("%b"), 13, MUTED))
            break
    busy_row = 0
    busy_score = -1
    for ri in range(7):
        score = 0
        for column in grid:
            cell_d = column[ri] if ri < len(column) else None
            if cell_d:
                score += cell_d["count"]
        if score > busy_score:
            busy_score = score
            busy_row = ri
    for i, column in enumerate(grid):
        for ri in range(7):
            cell_d = column[ri] if ri < len(column) else None
            count = cell_d["count"] if cell_d else 0
            color = led_color(count)
            a(
                f'<rect x="{gx + i * step:.1f}" y="{gy + ri * step:.1f}" '
                f'width="{cell}" height="{cell}" rx="2" fill="{color}"/>'
            )
    travel = max(0, (n - 5) * step)
    sy = gy + busy_row * step
    a(
        f'<g>'
        f'<animateTransform attributeName="transform" type="translate" '
        f'values="0 0; {travel:.0f} 0; 0 0" keyTimes="0; 0.72; 1" '
        f'dur="9s" repeatCount="indefinite"/>'
    )
    for s in range(4):
        fill = HEAT if s == 3 else GLOW
        a(
            f'<rect class="hot" x="{gx + s * step:.1f}" y="{sy:.1f}" '
            f'width="{cell}" height="{cell}" rx="2" fill="{fill}"/>'
        )
    a("</g>")
    a(text(PAD + 18, snake_y + snake_h - 16, "$ snake --eat-commits", 15, MUTED))
    a(text(W - PAD - 18, snake_y + snake_h - 16, "less   ▮ ▮ ▮ ▮   more", 14, MUTED, "end"))

    # flagships
    a(panel(PAD, flag_y, W - PAD * 2, flag_h))
    a(text(PAD + 18, flag_y + 28, "flagship", 16, VIOLET))
    for i, proj in enumerate(FLAGSHIPS):
        ry = flag_y + flag_head + 12 + i * flag_row
        a(f'<rect x="{PAD + 16}" y="{ry - 16}" width="6" height="28" rx="2" fill="{HEAT}"/>')
        a(text(PAD + 34, ry + 6, proj["name"], 18, INK, "start", "700"))
        a(text(PAD + 200, ry + 6, proj["blurb"], 16, MUTED))
        state = "public" if proj.get("href") else "shipping"
        a(text(W - PAD - 18, ry + 6, state, 14, VIOLET if proj.get("href") else MUTED, "end"))

    # open source queue
    a(panel(PAD, oss_y, W - PAD * 2, oss_h))
    a(text(PAD + 18, oss_y + 28, "open source  ·  next", 16, VIOLET))
    a(text(W - PAD - 18, oss_y + 28, "lands here as it merges", 15, MUTED, "end"))
    for i, item in enumerate(OSS_QUEUE):
        ry = oss_y + oss_head + 20 + i * oss_row
        a(text(PAD + 18, ry, "▸  " + item["target"], 17, INK, "start", "600"))
        a(text(PAD + 280, ry, item["intent"], 16, MUTED))
        a(text(W - PAD - 18, ry, "queued", 15, HEAT, "end"))

    a(
        text(
            PAD + 4,
            foot_y + 24,
            f"{total:,} contributions all-time   ·   {last_year:,} this year",
            16,
            GLOW,
        )
    )
    best = data.get("best_day") or {}
    a(
        text(
            W - PAD,
            foot_y + 24,
            f"best day {best.get('count', 0)} on {best.get('date', '')}",
            15,
            MUTED,
            "end",
        )
    )
    a("</svg>")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("".join(parts))
    print(f"wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()
