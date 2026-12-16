#!/usr/bin/env python3
"""
Build cage.svg — a night shift in server cage 03.

The last 53 weeks are an isometric cold aisle (one rack per week, seven
blades per rack). Around it: a boot sequence, an htop-style shift board,
a weekday punch, and the three mission plates. One SVG, no JavaScript.
"""
import datetime
import html
import json
import os
import re

from profile_config import (
    CAGE_SERVICES,
    CERT_CHIP,
    FULL_NAME,
    LOCATION,
    MISSIONS,
    ROLE_LINE,
)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
DATA = os.path.join(ROOT, "data", "contributions.json")
README = os.path.join(ROOT, "README.md")
OUT = os.path.join(ROOT, "cage.svg")

W = 1100
BG = "#07060d"
BG2 = "#100c18"
PANEL = "#141022"
STEEL = "#1c1630"
FRAME = "#3a2d55"
INK = "#f4efff"
MUTED = "#9b8cb8"
VIOLET = "#c4b5fd"
GLOW = "#f5f3ff"
HEAT = "#fb7185"
GREEN = "#c4b5fd"
RED = "#ff5f56"
YELLOW = "#ffbd2e"
DOT = "#27c93f"
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(s):
    return html.escape(str(s))


def led_color(count):
    if count <= 0:
        return "#241c38"
    if count == 1:
        return "#5b21b6"
    if count <= 3:
        return "#7c3aed"
    if count <= 7:
        return "#c4b5fd"
    return "#f5f3ff"


def build_grid(days):
    """53-ish columns, Sunday-first, matching a GitHub year."""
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


def weekday_totals(days):
    totals = [0] * 7  # Mon..Sun
    for d in days:
        date = datetime.date.fromisoformat(d["date"])
        totals[date.weekday()] += d["count"]
    return totals


def read_ops_log():
    if not os.path.exists(README):
        return []
    text = open(README, encoding="utf-8").read()
    m = re.search(
        r"<!-- START_SECTION:ops_log -->(.*)<!-- END_SECTION:ops_log -->",
        text,
        re.S,
    )
    if not m:
        return []
    lines = []
    for raw in m.group(1).splitlines():
        line = raw.strip().lstrip("-").strip().strip("`").strip()
        if line and not line.startswith("_"):
            lines.append(line)
    return lines[:5]


def rack_sizes(n, usable):
    """Oldest racks are small and far; the newest rack is in the foreground."""
    raw = []
    for i in range(n):
        t = i / max(1, n - 1)
        fw = 7 + 13 * (t ** 1.35)
        fh = 34 + 62 * (t ** 1.35)
        gap = 1.2 + 2.2 * t
        raw.append((fw, fh, gap))
    total = sum(fw + gap for fw, fh, gap in raw)
    scale = usable / total
    return [(fw * scale, fh * scale, gap * scale) for fw, fh, gap in raw]


def main():
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    days = data["days"]
    grid = build_grid(days)
    n = len(grid)
    best = data.get("best_day") or {}
    best_date = best.get("date")
    streak = data.get("current_streak") or {}
    streak_dates = set()
    if streak.get("start") and streak.get("end") and streak.get("length"):
        cur = datetime.date.fromisoformat(streak["start"])
        end = datetime.date.fromisoformat(streak["end"])
        while cur <= end:
            streak_dates.add(cur.isoformat())
            cur += datetime.timedelta(days=1)

    # layout
    pad = 22
    y = 0
    title_h = 34
    y = title_h
    boot_y = y + 12
    boot_h = 86
    aisle_y = boot_y + boot_h + 12
    aisle_h = 228
    board_y = aisle_y + aisle_h + 12
    board_h = 176
    punch_y = board_y + board_h + 12
    punch_h = 72
    plate_y = punch_y + punch_h + 12
    plate_h = 108
    foot_y = plate_y + plate_h + 10
    H = foot_y + 32

    sizes = rack_sizes(n, W - pad * 2 - 28)
    floor = aisle_y + aisle_h - 28

    parts = []
    a = parts.append
    a(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{esc(FULL_NAME)} — cage 03 night shift">'
    )
    a(
        "<style>"
        "@keyframes blink { 50% { opacity: 0 } }"
        ".cursor { animation: blink 1.05s step-end infinite }"
        "@keyframes chase { to { stroke-dashoffset: -120 } }"
        ".cable { stroke-dasharray: 10 14; animation: chase 2.6s linear infinite }"
        "@keyframes heat { 0%,100% { opacity: 1 } 50% { opacity: .45 } }"
        ".hot { animation: heat 2.2s ease-in-out infinite }"
        "@keyframes rise { from { opacity: .2 } to { opacity: 1 } }"
        ".boot { animation: rise .45s ease both }"
        "@keyframes spin { to { transform: rotate(360deg) } }"
        ".fan { transform-box: fill-box; transform-origin: center; "
        "animation: spin 1.8s linear infinite }"
        "</style>"
    )
    a(
        "<defs>"
        f'<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{BG2}"/>'
        f'<stop offset="100%" stop-color="{BG}"/>'
        "</linearGradient>"
        f'<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#2a1d42"/>'
        f'<stop offset="100%" stop-color="#07060d"/>'
        "</linearGradient>"
        '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<rect width="4" height="1" fill="#000" opacity="0.18"/>'
        "</pattern>"
        "</defs>"
    )
    a(f'<rect width="100%" height="100%" rx="14" fill="url(#bg)" stroke="{FRAME}"/>')
    a(f'<rect width="100%" height="{title_h}" rx="14" fill="{BG2}"/>')
    a(f'<rect y="{title_h - 14}" width="100%" height="14" fill="{BG2}"/>')
    for i, col in enumerate((RED, YELLOW, DOT)):
        a(f'<circle cx="{18 + i * 16}" cy="{title_h / 2}" r="5" fill="{col}"/>')
    a(
        f'<text x="{W / 2}" y="{title_h / 2 + 4}" text-anchor="middle" '
        f'font-family="{FONT}" font-size="12" fill="{MUTED}">'
        f"manan@cage-03: ~/night-shift</text>"
    )

    # ---- boot ----
    a(
        f'<rect x="{pad}" y="{boot_y}" width="{W - pad * 2}" height="{boot_h}" '
        f'rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
    )
    boot_lines = [
        (f"cage-03 login: manan", INK, False),
        ("POST  proxmox ............... online", GREEN, False),
        ("POST  kube-apiserver ........ ready", GREEN, False),
        ("POST  otel-collector ........ scraping", VIOLET, False),
        (f"shift  night  ·  {LOCATION}  ·  {CERT_CHIP}", VIOLET, True),
    ]
    for i, (text, color, cursor) in enumerate(boot_lines):
        delay = 0.12 + i * 0.12
        a(
            f'<text class="boot" style="animation-delay:{delay:.2f}s" '
            f'x="{pad + 16}" y="{boot_y + 20 + i * 14}" '
            f'font-family="{FONT}" font-size="12" fill="{color}">'
            f"{esc(text)}</text>"
        )
    login = boot_lines[0][0]
    cursor_x = pad + 16 + len(login) * 7.2
    a(
        f'<rect class="cursor" x="{cursor_x:.1f}" y="{boot_y + 10}" '
        f'width="7" height="12" fill="{HEAT}"/>'
    )

    # ---- aisle ----
    a(
        f'<rect x="{pad}" y="{aisle_y}" width="{W - pad * 2}" height="{aisle_h}" '
        f'rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
    )
    a(
        f'<rect x="{pad}" y="{aisle_y}" width="{W - pad * 2}" height="{aisle_h}" '
        f'rx="10" fill="url(#scan)"/>'
    )
    a(
        f'<text x="{pad + 14}" y="{aisle_y + 18}" font-family="{FONT}" '
        f'font-size="11" fill="{VIOLET}">COLD AISLE  ·  53 RACKS  ·  ONE BLADE PER DAY</text>'
    )
    # cable tray
    tray_y = aisle_y + 32
    a(
        f'<line class="cable" x1="{pad + 16}" y1="{tray_y}" x2="{W - pad - 70}" '
        f'y2="{tray_y}" stroke="{VIOLET}" stroke-width="2" opacity="0.85"/>'
    )
    a(
        f'<line x1="{pad + 16}" y1="{tray_y + 5}" x2="{W - pad - 70}" '
        f'y2="{tray_y + 5}" stroke="{FRAME}" stroke-width="1"/>'
    )
    # floor
    a(
        f'<rect x="{pad + 8}" y="{floor}" width="{W - pad * 2 - 16}" height="22" '
        f'fill="url(#floor)"/>'
    )
    # CRAC fan
    fan_cx, fan_cy, fan_r = W - pad - 36, aisle_y + 78, 16
    a(f'<circle cx="{fan_cx}" cy="{fan_cy}" r="{fan_r + 4}" fill="none" stroke="{FRAME}"/>')
    a(
        f'<g class="fan">'
        f'<circle cx="{fan_cx}" cy="{fan_cy}" r="2" fill="{VIOLET}"/>'
        f'<path d="M {fan_cx} {fan_cy} q 8 -14 2 -2" fill="{VIOLET}" opacity="0.8"/>'
        f'<path d="M {fan_cx} {fan_cy} q 14 6 2 2" fill="{VIOLET}" opacity="0.8"/>'
        f'<path d="M {fan_cx} {fan_cy} q -8 14 -2 2" fill="{VIOLET}" opacity="0.8"/>'
        f'<path d="M {fan_cx} {fan_cy} q -14 -6 -2 -2" fill="{VIOLET}" opacity="0.8"/>'
        f"</g>"
    )
    a(
        f'<text x="{fan_cx}" y="{fan_cy + fan_r + 16}" text-anchor="middle" '
        f'font-family="{FONT}" font-size="9" fill="{MUTED}">CRAC</text>'
    )

    x = pad + 14
    month_seen = set()
    last_label_x = -999
    for i, column in enumerate(grid):
        fw, fh, gap = sizes[i]
        dx = max(2.2, fw * 0.34)
        dy = max(2.0, fh * 0.08)
        # top
        a(
            f'<polygon points="{x:.1f},{floor - fh:.1f} {x + fw:.1f},{floor - fh:.1f} '
            f'{x + fw + dx:.1f},{floor - fh - dy:.1f} {x + dx:.1f},{floor - fh - dy:.1f}" '
            f'fill="#2a2040" stroke="{FRAME}" stroke-width="0.6"/>'
        )
        # side
        a(
            f'<polygon points="{x + fw:.1f},{floor - fh:.1f} {x + fw + dx:.1f},{floor - fh - dy:.1f} '
            f'{x + fw + dx:.1f},{floor - dy:.1f} {x + fw:.1f},{floor:.1f}" '
            f'fill="#120e1c" stroke="{FRAME}" stroke-width="0.6"/>'
        )
        # front
        a(
            f'<rect x="{x:.1f}" y="{floor - fh:.1f}" width="{fw:.1f}" height="{fh:.1f}" '
            f'fill="#1a1428" stroke="{FRAME}" stroke-width="0.6"/>'
        )
        slot = fh / 7
        labeled = False
        for ri, cell in enumerate(column):
            if cell is None:
                continue
            count = cell["count"]
            date_s = cell["date"]
            by = floor - fh + ri * slot
            inset = max(0.8, fw * 0.14)
            lh = max(1.4, slot * 0.62)
            color = led_color(count)
            hot = " hot" if count >= 4 or date_s == best_date else ""
            stroke = HEAT if date_s == best_date else "none"
            sw = 0.8 if date_s == best_date else 0
            a(
                f'<rect class="led{hot}" x="{x + inset:.1f}" y="{by + (slot - lh) / 2:.1f}" '
                f'width="{fw - inset * 2:.1f}" height="{lh:.1f}" rx="0.6" fill="{color}" '
                f'stroke="{stroke}" stroke-width="{sw}">'
                f"<title>{date_s}: {count}</title></rect>"
            )
            if date_s in streak_dates:
                a(
                    f'<rect x="{x:.1f}" y="{floor + 3:.1f}" width="{fw:.1f}" height="2.2" '
                    f'fill="{HEAT}"/>'
                )
            if not labeled:
                date = datetime.date.fromisoformat(date_s)
                key = (date.year, date.month)
                if key not in month_seen and date.day <= 7 and x - last_label_x > 46:
                    month_seen.add(key)
                    last_label_x = x
                    labeled = True
                    a(
                        f'<text x="{x:.1f}" y="{aisle_y + 34}" font-family="{FONT}" '
                        f'font-size="9" fill="{MUTED}">{date.strftime("%b")}</text>'
                    )
        x += fw + gap

    # ---- shift board ----
    gap = 12
    col_w = (W - pad * 2 - gap) / 2
    a(
        f'<rect x="{pad}" y="{board_y}" width="{col_w:.1f}" height="{board_h}" '
        f'rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
    )
    a(
        f'<rect x="{pad + col_w + gap:.1f}" y="{board_y}" width="{col_w:.1f}" '
        f'height="{board_h}" rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
    )
    a(
        f'<text x="{pad + 14}" y="{board_y + 20}" font-family="{FONT}" '
        f'font-size="11" fill="{VIOLET}">HTOP  ·  SERVICES</text>'
    )
    since = data["range"]["start"]
    a(
        f'<text x="{pad + 14}" y="{board_y + 36}" font-family="{FONT}" '
        f'font-size="10" fill="{MUTED}">uptime since {since}  ·  {esc(ROLE_LINE)}</text>'
    )
    name_w = 136
    bar_max = col_w - name_w - 36
    for i, (name, load, _kind) in enumerate(CAGE_SERVICES):
        yy = board_y + 56 + i * 18
        a(
            f'<text x="{pad + 14}" y="{yy}" font-family="{FONT}" font-size="11" '
            f'fill="{INK}">{esc(name)}</text>'
        )
        bx = pad + 14 + name_w
        a(
            f'<rect x="{bx}" y="{yy - 9}" width="{bar_max:.1f}" height="8" rx="2" '
            f'fill="#0c0914" stroke="{FRAME}"/>'
        )
        a(
            f'<rect x="{bx}" y="{yy - 9}" width="{bar_max * load:.1f}" height="8" '
            f'rx="2" fill="{GLOW if load > 0.7 else VIOLET}"/>'
        )

    a(
        f'<text x="{pad + col_w + gap + 14:.1f}" y="{board_y + 20}" '
        f'font-family="{FONT}" font-size="11" fill="{VIOLET}">GIT LOG  ·  PUBLIC</text>'
    )
    logs = read_ops_log()
    recent = [d for d in days if d["count"] > 0][-4:]
    for d in recent:
        logs.append(f"{d['date']} · {d['count']} contributions")
    if not logs:
        logs = ["no public events cached yet"]
    for i, line in enumerate(logs[:6]):
        shown = line if len(line) <= 52 else line[:49] + "..."
        a(
            f'<text x="{pad + col_w + gap + 14:.1f}" y="{board_y + 46 + i * 20}" '
            f'font-family="{FONT}" font-size="11" fill="{INK}">'
            f'<tspan fill="{HEAT}">▸ </tspan>{esc(shown)}</text>'
        )

    # ---- weekday punch ----
    a(
        f'<rect x="{pad}" y="{punch_y}" width="{W - pad * 2}" height="{punch_h}" '
        f'rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
    )
    a(
        f'<text x="{pad + 14}" y="{punch_y + 20}" font-family="{FONT}" '
        f'font-size="11" fill="{VIOLET}">SHIFT PATTERN  ·  WEEKDAY LOAD</text>'
    )
    totals = weekday_totals(days)
    peak = max(totals) or 1
    names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    slot_w = (W - pad * 2 - 28) / 7
    for i, (name, total) in enumerate(zip(names, totals)):
        bx = pad + 14 + i * slot_w
        bh = 6 + 28 * (total / peak)
        a(
            f'<rect x="{bx:.1f}" y="{punch_y + 58 - bh:.1f}" width="{slot_w - 18:.1f}" '
            f'height="{bh:.1f}" rx="2" fill="{GLOW if i >= 5 else VIOLET}" opacity="0.95"/>'
        )
        a(
            f'<text x="{bx:.1f}" y="{punch_y + 68}" font-family="{FONT}" '
            f'font-size="10" fill="{MUTED}">{name}</text>'
        )

    # ---- mission plates ----
    pw = (W - pad * 2 - gap * 2) / 3
    for i, mission in enumerate(MISSIONS[:3]):
        px = pad + i * (pw + gap)
        a(
            f'<rect x="{px:.1f}" y="{plate_y}" width="{pw:.1f}" height="{plate_h}" '
            f'rx="10" fill="{PANEL}" stroke="{FRAME}"/>'
        )
        a(f'<rect x="{px:.1f}" y="{plate_y}" width="4" height="{plate_h}" fill="{HEAT}"/>')
        a(
            f'<text x="{px + 16:.1f}" y="{plate_y + 24}" font-family="{FONT}" '
            f'font-size="11" fill="{VIOLET}">{esc(mission["id"])}</text>'
        )
        a(
            f'<text x="{px + 16:.1f}" y="{plate_y + 48}" font-family="{FONT}" '
            f'font-size="13" font-weight="700" fill="{INK}">{esc(mission["title"])}</text>'
        )
        outcome = mission["outcome"]
        if len(outcome) > 46:
            outcome = outcome[:43] + "..."
        a(
            f'<text x="{px + 16:.1f}" y="{plate_y + 70}" font-family="{FONT}" '
            f'font-size="11" fill="{MUTED}">{esc(outcome)}</text>'
        )
        a(
            f'<text x="{px + 16:.1f}" y="{plate_y + 90}" font-family="{FONT}" '
            f'font-size="11" fill="{VIOLET}">{esc(mission["stack"])}</text>'
        )

    total = data["total_contributions"]
    last_year = data.get("last_year_contributions", total)
    cs = (data.get("current_streak") or {}).get("length", 0)
    ls = (data.get("longest_streak") or {}).get("length", 0)
    a(
        f'<text x="{pad}" y="{foot_y + 18}" font-family="{FONT}" font-size="12">'
        f'<tspan fill="{GLOW}" font-weight="700">{total:,}</tspan>'
        f'<tspan fill="{MUTED}"> contributions all-time · </tspan>'
        f'<tspan fill="{VIOLET}" font-weight="700">{last_year:,}</tspan>'
        f'<tspan fill="{MUTED}"> this year · streak </tspan>'
        f'<tspan fill="{INK}">{cs}d</tspan>'
        f'<tspan fill="{MUTED}"> · longest </tspan>'
        f'<tspan fill="{INK}">{ls}d</tspan>'
        f"</text>"
    )
    a(
        f'<text x="{W - pad}" y="{foot_y + 18}" text-anchor="end" '
        f'font-family="{FONT}" font-size="11" fill="{MUTED}">'
        f"best day {best.get('count', 0)} on {best.get('date', '—')}</text>"
    )

    a("</svg>")
    svg = "".join(parts)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {OUT} ({len(svg)} bytes, {W}x{H}, {n} racks)")


if __name__ == "__main__":
    main()
