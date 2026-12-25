#!/usr/bin/env python3
"""Render the seven cream-editorial SVG charts from the CSV files in data/.

Pure Python standard library. No external binaries are required.
Run from the repository root:

    python3 scripts/render_charts.py
"""

from __future__ import annotations

import csv
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHARTS = ROOT / "charts"

BG = "#F7F4EE"
INK = "#1F1B16"
MUTED = "#6B655C"
SOFT = "#8A8378"
GRID = "#E4DDD2"
RULE = "#DDD6CA"
TERR = "#B5392A"
TERR_SOFT = "#E0A398"
TERR_MID = "#D48478"
TEAL = "#3C6E85"
TEAL_DEEP = "#2F5C72"
PLUM = "#6E4A62"
SLATE = "#8E99A3"
CREAM = "#F7F4EE"

SERIF = "Libre Baskerville, IBM Plex Serif, Georgia, serif"
SANS = "IBM Plex Sans, Liberation Sans, Arial, sans-serif"


def read_csv(name: str) -> list[dict[str, str]]:
    with open(DATA / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def fmt_int(n: int | float | str) -> str:
    return f"{int(n):,}"


def svg_open(width: int, height: int, title: str) -> list[str]:
    return [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">',
        f"<title>{escape(title)}</title>",
        f'<rect width="{width}" height="{height}" fill="{BG}"/>',
        f'<rect width="{width}" height="8" fill="{TERR}"/>',
    ]


def text(
    x: float,
    y: float,
    content: str,
    *,
    size: float = 16,
    fill: str = INK,
    weight: str = "400",
    anchor: str = "start",
    family: str = SANS,
    spacing: str | None = None,
    italic: bool = False,
) -> str:
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    style = ' font-style="italic"' if italic else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}{style}>'
        f"{escape(content)}</text>"
    )


def header(parts: list[str], eyebrow: str, title: str, subtitle: str, x: float = 56, title_size: float = 32) -> None:
    parts.append(f'<rect x="{x}" y="42" width="28" height="3" fill="{TERR}"/>')
    parts.append(text(x + 38, 48, eyebrow, size=13, fill=TERR, weight="600", spacing="1.6"))
    parts.append(text(x, 92, title, size=title_size, fill=INK, weight="700", family=SERIF))
    parts.append(text(x, 124, subtitle, size=16, fill=MUTED))


def footer(parts: list[str], width: int, height: int, source: str, x: float = 56) -> None:
    y = height - 42
    parts.append(f'<line x1="{x}" y1="{y - 18}" x2="{width - x}" y2="{y - 18}" stroke="{RULE}" stroke-width="1"/>')
    parts.append(text(x, y + 4, source, size=13, fill=SOFT))


def write_svg(name: str, parts: list[str]) -> None:
    parts.append("</svg>")
    CHARTS.mkdir(parents=True, exist_ok=True)
    path = CHARTS / name
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size} bytes)")


def age_rows() -> list[dict[str, str]]:
    rows = read_csv("women_lung_age_2024.csv")
    keep = {"50–54", "55–59", "60–64", "65–69", "70–74", "75–79", "80–84", "85+"}
    return [r for r in rows if r["age_band"] in keep]


def cover() -> None:
    w, h = 1500, 600
    parts = svg_open(w, h, "Why Lung Cancer Hits Older Japanese Women Who Never Smoked")
    parts.append(
        f'<defs><radialGradient id="wash" cx="86%" cy="22%" r="70%">'
        f'<stop offset="0%" stop-color="#F3EADF"/>'
        f'<stop offset="62%" stop-color="{BG}"/>'
        f"</radialGradient></defs>"
    )
    parts.append(f'<rect y="8" width="{w}" height="{h - 8}" fill="url(#wash)"/>')

    parts.append(f'<rect x="78" y="78" width="30" height="3" fill="{TERR}"/>')
    parts.append(text(118, 84, "JAPAN DATA ANALYSIS  ·  2024–2026", size=15, fill=TERR, weight="600", spacing="1.8"))
    parts.append(text(78, 168, "Why Lung Cancer Hits", size=52, weight="700", family=SERIF))
    parts.append(text(78, 232, "Older Japanese Women", size=52, weight="700", family=SERIF))
    parts.append(
        f'<text x="78" y="296" font-family="{SERIF}" font-size="52" font-weight="700" fill="{INK}">'
        f'Who <tspan fill="{TERR}">Never Smoked</tspan></text>'
    )
    parts.append(text(78, 352, "In aging Japan, most female lung cancer deaths occur past 75, most female", size=20, fill="#4F4C46"))
    parts.append(text(78, 382, "patients never smoked, and EGFR mutations are the dominant driver.", size=20, fill="#4F4C46"))
    parts.append(f'<line x1="78" y1="418" x2="860" y2="418" stroke="{RULE}" stroke-width="1"/>')

    kpis = [
        ("76.2%", "DEATHS AT AGE 75+ (2024)", TERR),
        ("74.1%", "NEVER SMOKED (WOMEN)", INK),
        ("62.6%", "EGFR+ (5 JAPAN HOSPITALS)", INK),
    ]
    x = 78
    for value, label, color in kpis:
        parts.append(text(x, 478, value, size=36, fill=color, weight="700"))
        parts.append(text(x, 508, label, size=12, fill=SOFT, weight="600", spacing="1.1"))
        x += 260

    parts.append(text(1418, 92, "JAPANESE WOMEN  ·  LUNG CANCER DEATHS BY AGE (2024)", size=12, fill=SOFT, weight="600", anchor="end", spacing="1.2"))

    bands = age_rows()
    values = [int(r["deaths"]) for r in bands]
    labels = [r["age_band"] for r in bands]
    left, right = 980, 1400
    top, bottom = 150, 470
    vmax = 10000
    n = len(values)
    xs = [left + i * (right - left) / (n - 1) for i in range(n)]

    def y_of(v: float) -> float:
        return bottom - (v / vmax) * (bottom - top)

    pts = [(xs[i], y_of(values[i])) for i in range(n)]
    area = f"M {pts[0][0]:.1f} {bottom:.1f} " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts) + f" L {pts[-1][0]:.1f} {bottom:.1f} Z"
    parts.append(f'<path d="{area}" fill="{TERR}" fill-opacity="0.12"/>')
    line = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    parts.append(f'<path d="{line}" fill="none" stroke="{TERR}" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(pts):
        r = 6.2 if i == n - 1 else 4.4
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{TERR}"/>')
    parts.append(text(pts[-1][0], pts[-1][1] - 16, "8,918 deaths", size=15, fill=TERR, weight="700", anchor="end"))

    for i, lab in enumerate(labels):
        if lab in {"50–54", "70–74", "85+"}:
            parts.append(text(xs[i], bottom + 28, lab, size=14, fill=MUTED, anchor="middle"))
    parts.append(text((left + right) / 2, bottom + 54, "Age band (NCC Japan / MHLW 2024 final)", size=13, fill=SOFT, anchor="middle"))
    write_svg("cover_women.svg", parts)


def women_age() -> None:
    w, h = 1100, 640
    parts = svg_open(w, h, "Female lung cancer deaths rise sharply into old age")
    header(
        parts,
        "JAPAN  ·  NATIONAL CANCER CENTER / MHLW VITAL STATISTICS (2024 FINAL)",
        "Female lung cancer deaths rise sharply into old age",
        "Lung cancer deaths among Japanese women by age band (2024 final). 76.2% occur at age 75+ and 38.4% at 85+.",
    )
    bands = age_rows()
    values = [int(r["deaths"]) for r in bands]
    labels = [r["age_band"] for r in bands]

    left, right = 118, 1040
    top, bottom = 188, 530
    vmax = 10000
    plot_h = bottom - top

    def y_of(v: float) -> float:
        return bottom - (v / vmax) * plot_h

    for tick in range(0, 10001, 2000):
        y = y_of(tick)
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(left - 14, y + 5, fmt_int(tick), size=14, fill=SOFT, anchor="end"))

    n = len(values)
    slot = (right - left) / n
    bar_w = slot * 0.52
    older = {"75–79", "80–84", "85+"}
    mid = {"65–69", "70–74"}
    for i, (lab, val) in enumerate(zip(labels, values)):
        cx = left + slot * i + slot / 2
        x = cx - bar_w / 2
        y = y_of(val)
        if lab in older:
            color = TERR
        elif lab in mid:
            color = TERR_MID
        else:
            color = TERR_SOFT
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bottom - y:.1f}" rx="3" fill="{color}"/>')
        parts.append(text(cx, y - 10, fmt_int(val), size=16, fill=INK, weight="700", anchor="middle"))
        parts.append(text(cx, bottom + 28, lab, size=15, fill=INK, weight="600", anchor="middle"))

    # bracket over 75+
    i75 = labels.index("75–79")
    x1 = left + slot * i75 + slot * 0.18
    x2 = left + slot * (n - 1) + slot * 0.82
    by = 168
    parts.append(f'<path d="M {x1:.1f} {by + 10} L {x1:.1f} {by} L {x2:.1f} {by} L {x2:.1f} {by + 10}" fill="none" stroke="{TERR}" stroke-width="1.6"/>')
    parts.append(text((x1 + x2) / 2, by - 8, "76.2% of women’s lung cancer deaths (age 75+)", size=14, fill=TERR, weight="700", anchor="middle"))

    footer(parts, w, h, "Source: National Cancer Center Japan / MHLW Vital Statistics (2024 final). Japanese women only; registry reports ages 85 and older as a single band.")
    write_svg("women_lung_age_2024.svg", parts)


def seven_year() -> None:
    w, h = 1100, 620
    parts = svg_open(w, h, "Last 7 years: older vs. young women (2018–2024)")
    header(
        parts,
        "JAPAN  ·  NATIONAL CANCER CENTER / MHLW VITAL STATISTICS (2018–2024 FINAL)",
        "Last 7 years: older vs. young women (2018–2024)",
        "Percent change in annual lung cancer deaths since 2018, Japanese women only. Ages 75+ rose 15.6%; under-50 deaths fell 31.2%.",
    )
    rows = read_csv("women_lung_7yr_2018_2024.csv")
    years = [int(r["year"]) for r in rows]
    older = [float(r["pct_change_since_2018_75_plus"]) for r in rows]
    young = [float(r["pct_change_since_2018_under_50"]) for r in rows]

    left, right = 120, 980
    top, bottom = 210, 520
    ymin, ymax = -40, 20

    def y_of(v: float) -> float:
        return bottom - (v - ymin) / (ymax - ymin) * (bottom - top)

    def x_of(i: int) -> float:
        return left + i * (right - left) / (len(years) - 1)

    for tick in range(-40, 21, 10):
        y = y_of(tick)
        dash = ' stroke-dasharray="5 5"' if tick == 0 else ""
        color = "#C9C1B4" if tick == 0 else GRID
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}" stroke="{color}" stroke-width="1"{dash}/>')
        label = f"{tick:+d}%" if tick != 0 else "0%"
        parts.append(text(left - 14, y + 5, label, size=14, fill=SOFT, anchor="end"))

    parts.append(
        f'<text x="42" y="{(top + bottom) / 2:.1f}" font-family="{SANS}" font-size="14" fill="{MUTED}" '
        f'text-anchor="middle" transform="rotate(-90 42 {(top + bottom) / 2:.1f})">% change vs. 2018</text>'
    )

    def series(vals: list[float], color: str) -> None:
        pts = [(x_of(i), y_of(v)) for i, v in enumerate(vals)]
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        for i, (x, y) in enumerate(pts):
            r = 6 if i == len(pts) - 1 else 4.5
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BG}" stroke="{color}" stroke-width="2.6"/>')

    series(older, TERR)
    series(young, TEAL)
    parts.append(text(x_of(len(years) - 1) + 16, y_of(older[-1]) + 5, "+15.6%", size=16, fill=TERR, weight="700"))
    parts.append(text(x_of(len(years) - 1) + 16, y_of(young[-1]) + 5, "−31.2%", size=16, fill=TEAL, weight="700"))

    for i, year in enumerate(years):
        parts.append(text(x_of(i), bottom + 30, str(year), size=15, fill=INK, weight="600", anchor="middle"))

    # legend
    parts.append(f'<line x1="150" y1="168" x2="186" y2="168" stroke="{TERR}" stroke-width="3"/>')
    parts.append(f'<circle cx="168" cy="168" r="4.5" fill="{BG}" stroke="{TERR}" stroke-width="2.4"/>')
    parts.append(text(196, 173, "Ages 75+ (15,329 → 17,713)", size=15, fill=TERR, weight="600"))
    parts.append(f'<line x1="500" y1="168" x2="536" y2="168" stroke="{TEAL}" stroke-width="3"/>')
    parts.append(f'<circle cx="518" cy="168" r="4.5" fill="{BG}" stroke="{TEAL}" stroke-width="2.4"/>')
    parts.append(text(546, 173, "Under 50 (285 → 196)", size=15, fill=TEAL, weight="600"))

    footer(parts, w, h, "Source: National Cancer Center Japan / MHLW Vital Statistics, 1958–2024 final. Japanese women only. Shown as % change vs. 2018.")
    write_svg("women_7yr_older_vs_young.svg", parts)


def never_smokers() -> None:
    w, h = 1100, 500
    parts = svg_open(w, h, "Most Japanese women with lung cancer never smoked")
    header(
        parts,
        "JAPAN  ·  BIOBANK JAPAN COHORT (PMC5350589)",
        "Most Japanese women with lung cancer never smoked",
        "Share of lung cancer patients who are never-smokers: Japanese women vs. men (% comparison).",
    )
    rows = read_csv("lung_cancer_never_smokers_japan.csv")
    left, right = 340, 980
    top = 190
    axis_max = 100
    scale = (right - left) / axis_max

    for tick in range(0, 101, 20):
        x = left + tick * scale
        parts.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="400" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(x, 426, f"{tick}%", size=14, fill=SOFT, anchor="middle"))
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="400" stroke="#C9C1B4" stroke-width="1.4"/>')

    specs = [
        (rows[0], "Japanese women", TERR, 230),
        (rows[1], "Japanese men (comparison)", SLATE, 330),
    ]
    for row, label, color, cy in specs:
        pct = float(row["never_smoker_pct"])
        bw = pct * scale
        parts.append(text(left - 22, cy - 4, label, size=18, fill=INK, weight="700", anchor="end"))
        parts.append(text(left - 22, cy + 20, "Never-smokers · BioBank Japan (PMC5350589)", size=13, fill=SOFT, anchor="end"))
        parts.append(f'<rect x="{left}" y="{cy - 22}" width="{bw:.1f}" height="48" rx="3" fill="{color}"/>')
        parts.append(text(left + bw + 14, cy + 8, f"{pct:.1f}%", size=22, fill=color if color != SLATE else INK, weight="700"))

    footer(parts, w, h, "Source: BioBank Japan (PMC5350589). Men shown strictly as a percentage comparison.")
    write_svg("never_smokers_women_vs_men.svg", parts)


def exposures() -> None:
    w, h = 1240, 560
    parts = svg_open(w, h, "Non-smoking exposures explain only part of the burden")
    header(
        parts,
        "JAPAN  ·  NON-SMOKING EXPOSURE ESTIMATES (2012–2015)",
        "Non-smoking exposures explain only part of the burden",
        "Separate published estimates for Japan. Do not sum: years differ and exposures overlap. PM2.5 and radon are overall Japan estimates.",
    )
    rows = read_csv("lung_cancer_non_smoking_estimates_japan.csv")
    plotted = [
        ("Ambient PM2.5 air pollution", "(Japan overall)", float(next(r["pct_estimate"] for r in rows if r["factor"].startswith("Ambient"))), TEAL, "9.8%", "Modeled vs. 2005 levels (2015, GHM Open)"),
        ("Secondhand smoke", "(Japanese women)", float(next(r["pct_estimate"] for r in rows if r["scope"] == "Japanese women")), TERR, "9.1%", "vs. 1.4% in men (2015, GHM Open)"),
        ("Residential radon gas", "(Japan overall)", float(next(r["pct_estimate"] for r in rows if r["factor"].startswith("Residential"))), TEAL_DEEP, "4.2%", "95% CI 0.9–11.7% (2012, BEIR VI model)"),
    ]
    left, right = 360, 900
    top, bottom = 180, 460
    axis_max = 12
    scale = (right - left) / axis_max
    for tick in range(0, 13, 2):
        x = left + tick * scale
        parts.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(x, bottom + 26, f"{tick}%", size=14, fill=SOFT, anchor="middle"))
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#C9C1B4" stroke-width="1.4"/>')

    centers = [230, 320, 410]
    for (name, scope, pct, color, value, detail), cy in zip(plotted, centers):
        bw = pct * scale
        parts.append(text(left - 22, cy - 4, name, size=17, fill=INK, weight="700", anchor="end"))
        parts.append(text(left - 22, cy + 18, scope, size=13, fill=TERR if "women" in scope else SOFT, anchor="end"))
        parts.append(f'<rect x="{left}" y="{cy - 20}" width="{bw:.1f}" height="42" rx="3" fill="{color}"/>')
        parts.append(text(left + bw + 12, cy + 2, value, size=20, fill=color, weight="700"))
        parts.append(text(left + bw + 12, cy + 22, detail, size=13, fill=SOFT))

    footer(parts, w, h, "Sources: GHM Open (Hori et al. 2021; PMC11933966); Environ. Health Perspect. (PMC6072010, 2018). Independent overlapping estimates — do not add together.")
    write_svg("non_smoking_exposures_japan.svg", parts)


def egfr_hospitals() -> None:
    w, h = 1100, 680
    parts = svg_open(w, h, "EGFR mutations appear in 62.6% of never-smoking Japanese women")
    header(
        parts,
        "JAPAN  ·  FIVE HOSPITAL COHORTS (HUMAN MOLECULAR GENETICS, 2017)",
        "EGFR mutations appear in 62.6% of never-smoking Japanese women",
        "Share of tested never-smoking women with lung adenocarcinoma who carried an EGFR mutation, by Japanese hospital.",
        title_size=27,
    )
    rows = read_csv("egfr_never_smoking_women_japan_hmg2017.csv")
    by_name = {r["hospital"]: r for r in rows}
    order = [
        "Kanagawa Cancer Center",
        "Gunma University",
        "NCCH",
        "NCCHE",
        "Akita University",
        "Total (5 Japanese hospitals)",
    ]
    left, right = 340, 980
    top = 168
    axis_bottom = 575
    scale = (right - left) / 100
    for tick in range(0, 101, 20):
        x = left + tick * scale
        parts.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{axis_bottom}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(text(x, axis_bottom + 26, f"{tick}%", size=14, fill=SOFT, anchor="middle"))
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{axis_bottom}" stroke="#C9C1B4" stroke-width="1.4"/>')

    y = 196
    for name in order:
        row = by_name[name]
        pct = float(row["egfr_pct"])
        is_total = name.startswith("Total")
        color = TERR if is_total else TEAL
        if is_total:
            parts.append(f'<line x1="56" y1="{y - 28}" x2="{right}" y2="{y - 28}" stroke="{RULE}" stroke-width="1" stroke-dasharray="4 4"/>')
        tested = f'{fmt_int(row["egfr_pos"])} / {fmt_int(row["known_tested"])} tested · {fmt_int(row["not_examined"])} not examined'
        parts.append(text(left - 20, y + 2, name, size=16, fill=TERR if is_total else INK, weight="700", anchor="end"))
        parts.append(text(left - 20, y + 22, tested, size=12.5, fill=SOFT, anchor="end"))
        bw = pct * scale
        parts.append(f'<rect x="{left}" y="{y - 16}" width="{bw:.1f}" height="40" rx="3" fill="{color}"/>')
        parts.append(text(left + bw + 12, y + 10, f"{pct:.1f}%", size=18, fill=color, weight="700"))
        y += 62

    footer(parts, w, h, "Source: Human Molecular Genetics (Jan 2017). Five Japanese hospitals: 1,489 EGFR+ of 2,379 known. 298 unexamined BioBank Japan cases excluded.")
    write_svg("egfr_hospitals_japan_women.svg", parts)


def timeline() -> None:
    w, h = 1200, 720
    parts = svg_open(w, h, "When lung cancer starts developing — and how long survival runs")
    header(
        parts,
        "JAPAN DATA  ·  SILENT GROWTH, DIAGNOSIS, AND SURVIVAL",
        "When lung cancer starts developing — and how long survival runs",
        "A schematic, not a single clock. Doubling times describe visible growth. Survival after diagnosis changes sharply with stage and treatment.",
        x=48,
    )

    cards = [
        (40, 168, 360, 470, True),
        (420, 168, 360, 470, False),
        (800, 168, 360, 470, False),
    ]
    for x, y, cw, ch, dashed in cards:
        dash = ' stroke-dasharray="6 5"' if dashed else ""
        stroke = TERR if dashed else "#E0D8CC"
        parts.append(
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="16" fill="#FBF8F3" stroke="{stroke}" stroke-width="1.6"{dash}/>'
        )

    # Card 1
    parts.append(text(64, 204, "BEFORE DIAGNOSIS", size=13, fill=TERR, weight="700", spacing="1.4"))
    parts.append(text(64, 240, "Silent growth", size=26, weight="700", family=SERIF))
    parts.append(text(64, 270, "Modeled estimate, varies widely. Not a countdown", size=14, fill=MUTED))
    parts.append(text(64, 290, "from the first mutated cell.", size=14, fill=MUTED))

    items = [
        ("676 days", "median volume doubling time, EGFR-"),
        ("", "mutant NSCLC"),
        ("139 days", "without an EGFR mutation"),
        ("725 days", "ground-glass adenocarcinoma,"),
        ("", "Gunma"),
        ("177 days", "adenocarcinoma without ground-"),
        ("", "glass"),
    ]
    y = 332
    for lead, rest in items:
        if lead:
            parts.append(text(64, y, lead, size=16, fill=INK, weight="700"))
            # place rest after lead
            parts.append(text(64 + 78, y, rest, size=15, fill="#3E3A34"))
        else:
            parts.append(text(64 + 78, y, rest, size=15, fill="#3E3A34"))
        y += 24

    parts.append(text(64, y + 16, "International model: driver mutations can precede", size=14, fill=MUTED))
    parts.append(text(64, y + 36, "diagnosis by years to decades. No single year-count", size=14, fill=MUTED))
    parts.append(text(64, y + 56, "for lung adenocarcinoma.", size=14, fill=MUTED))
    parts.append(text(64, 600, "Nakamura et al., J Thorac Oncol 2014 · Obayashi et al.,", size=12, fill=SOFT))
    parts.append(text(64, 618, "J Thorac Dis 2018 · Gerstung et al., Nature 2020", size=12, fill=SOFT))
    parts.append(text(64, 636, "(international)", size=12, fill=SOFT))

    # Card 2
    parts.append(text(444, 204, "AT DIAGNOSIS", size=13, fill=TERR, weight="700", spacing="1.4"))
    parts.append(text(444, 240, "Japanese women", size=26, weight="700", family=SERIF))
    parts.append(text(444, 272, "Never-smoking women with lung adenocarcinoma,", size=14, fill=MUTED))
    parts.append(text(444, 292, "NCC Japan case series.", size=14, fill=MUTED))
    parts.append(text(444, 340, "59.9 years", size=18, weight="700"))
    parts.append(text(548, 340, "mean age at diagnosis (SD 8.1;", size=15, fill="#3E3A34"))
    parts.append(text(444, 364, "n=625)", size=15, fill="#3E3A34"))
    parts.append(text(444, 408, "3.3 years older", size=18, weight="700"))
    parts.append(text(572, 408, "than never-smoking men", size=15, fill="#3E3A34"))
    parts.append(text(444, 432, "(mean 56.6 years)", size=15, fill="#3E3A34"))
    parts.append(text(444, 476, "64.7 years", size=18, weight="700"))
    parts.append(text(548, 476, "BioBank Japan women within 90", size=15, fill="#3E3A34"))
    parts.append(text(444, 500, "days of diagnosis, including smokers", size=15, fill="#3E3A34"))
    parts.append(text(444, 600, "British Journal of Cancer 2024, Supplementary Table 1 ·", size=12, fill=SOFT))
    parts.append(text(444, 618, "BioBank Japan, PMC5350589", size=12, fill=SOFT))

    # Card 3
    parts.append(text(824, 204, "AFTER DIAGNOSIS", size=13, fill=TERR, weight="700", spacing="1.4"))
    parts.append(text(824, 240, "Survival by stage", size=26, weight="700", family=SERIF))
    parts.append(text(824, 272, "5-year relative survival, 2018 diagnoses. Stage is", size=14, fill=MUTED))
    parts.append(text(824, 292, "both sexes.", size=14, fill=MUTED))

    surv = read_csv("lung_cancer_survival_japan.csv")
    stages = [
        ("Localized", 81.1, TERR),
        ("Regional", 39.3, "#C45A4A"),
        ("Distant", 11.7, TERR_SOFT),
    ]
    bar_left = 910
    bar_max = 170
    y = 328
    for name, pct, color in stages:
        parts.append(text(824, y + 14, name, size=14, fill=INK, weight="600"))
        bw = bar_max * pct / 100
        parts.append(f'<rect x="{bar_left}" y="{y}" width="{bar_max}" height="18" rx="3" fill="#EFE8DE"/>')
        parts.append(f'<rect x="{bar_left}" y="{y}" width="{bw:.1f}" height="18" rx="3" fill="{color}"/>')
        parts.append(text(1140, y + 14, f"{pct:.1f}%", size=14, fill=INK, weight="700", anchor="end"))
        y += 36

    parts.append(text(824, 468, "48.8%", size=16, weight="700"))
    parts.append(text(878, 468, "Japanese women, all stages", size=14, fill="#3E3A34"))
    parts.append(text(824, 498, "38.5–49.0 months", size=16, weight="700"))
    parts.append(text(968, 498, "median OS, treated advanced", size=14, fill="#3E3A34"))
    parts.append(text(824, 520, "EGFR+ (NEJ009)", size=14, fill="#3E3A34"))
    parts.append(text(824, 550, "88 days", size=16, weight="700"))
    parts.append(text(896, 550, "median OS, best supportive care only", size=14, fill="#3E3A34"))
    parts.append(text(824, 572, "(selected NSCLC)", size=14, fill="#3E3A34"))
    parts.append(text(824, 612, "NCC Japan National Cancer Registry · NEJ009, JCO", size=12, fill=SOFT))
    parts.append(text(824, 630, "2022 · Sato et al., JJRS 2015", size=12, fill=SOFT))

    footer(
        parts,
        w,
        h,
        "Schematic, not to scale. Stage survival is both sexes combined because the national file does not split stage by sex. Group figures do not predict any one person’s course.",
        x=48,
    )
    write_svg("women_disease_timeline.svg", parts)


def main() -> None:
    cover()
    women_age()
    seven_year()
    never_smokers()
    exposures()
    egfr_hospitals()
    timeline()


if __name__ == "__main__":
    main()
