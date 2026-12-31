#!/usr/bin/env python3
"""
make_map.py — Generate the geographic context map (SVG) and geo dataset for the
Faraat weaving craft area (Torbat Jam, Razavi Khorasan, Iran).

Run: python3 scripts/make_map.py
Outputs: maps/torbat-jam-context.svg, maps/geo-data.csv
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parents[1]

# Verified public coordinates (source: Wikipedia)
PLACES = [
    {"name": "Torbat Jam (تربت جام)", "lon": 60.6761, "lat": 35.2669, "type": "city — primary craft center",
     "verification": "verified", "source": "https://en.wikipedia.org/wiki/Torbat-e_Jam"},
    {"name": "Bozd village (روستای بزد)", "lon": None, "lat": None, "type": "village — key Faraat-weaving center per press coverage",
     "verification": "location near Torbat Jam; exact coordinates pending field verification",
     "source": "https://www.irna.ir/news/86178414/"},
    {"name": "Mashhad (مشهد)", "lon": 59.6168, "lat": 36.2605, "type": "provincial capital — regional market hub",
     "verification": "verified", "source": "https://en.wikipedia.org/wiki/Mashhad"},
]


def geo_csv():
    p = REPO / "maps" / "geo-data.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["place", "latitude", "longitude", "type", "verification", "source_url"])
        for pl in PLACES:
            w.writerow([pl["name"], pl["lat"] if pl["lat"] else "pending", pl["lon"] if pl["lon"] else "pending",
                        pl["type"], pl["verification"], pl["source"]])
    print(f"wrote {p}")


def context_map():
    fig, ax = plt.subplots(figsize=(9, 6.5), dpi=150)
    ax.set_facecolor("#f7f4ee")

    mashhad = (59.6168, 36.2605)
    tjam = (60.6761, 35.2669)

    # connecting corridor (schematic)
    ax.plot([mashhad[0], tjam[0]], [mashhad[1], tjam[1]], linestyle="--", color="#8a7f6a", linewidth=1.6, zorder=1)
    ax.annotate("≈ 115–140 km\n(regional market corridor)", ((mashhad[0] + tjam[0]) / 2, (mashhad[1] + tjam[1]) / 2),
                fontsize=8.5, color="#6b6353", ha="center")

    # cities
    ax.scatter(*mashhad, s=120, color="#4c6ef5", zorder=3, edgecolor="white", linewidth=1.2)
    ax.scatter(*tjam, s=340, color="#d9480f", zorder=3, edgecolor="white", linewidth=1.4, marker="*")
    ax.annotate("Mashhad\n(provincial capital —\nregional market hub)", mashhad, textcoords="offset points",
                xytext=(-10, 12), fontsize=9, ha="right")
    ax.annotate("TORBAT JAM\n(primary center of Faraat weaving)", tjam, textcoords="offset points",
                xytext=(0, 16), fontsize=10, weight="bold", ha="center", color="#d9480f")

    # Bozd callout (no invented coordinates)
    ax.annotate("Bozd village — key weaving village\nper press coverage\n(exact location pending field verification)",
                xy=(tjam[0] - 0.05, tjam[1] - 0.05), xytext=(tjam[0] - 1.15, tjam[1] - 0.55),
                fontsize=8.5, color="#8a5a00",
                arrowprops=dict(arrowstyle="->", color="#b8860b", lw=1.1),
                bbox=dict(boxstyle="round,pad=0.35", fc="#fff7e0", ec="#b8860b", lw=0.8))

    # scale-ish framing
    ax.set_xlim(58.8, 61.9)
    ax.set_ylim(34.6, 36.9)
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.grid(color="#d8d2c4", linestyle=":", linewidth=0.6)
    ax.set_title("Faraat Weaving (Faraat-bafi) — Geographic Context\nTorbat Jam, Razavi Khorasan, Iran",
                 fontsize=13, weight="bold")
    fig.text(0.99, 0.01, "Schematic diagram — not to scale. Coordinates: Wikipedia (Torbat-e Jam; Mashhad). Bozd shown without coordinates pending verification.",
             fontsize=6.5, ha="right", color="#777777")
    fig.text(0.01, 0.01, "Faraat Weaving Knowledge Hub — maintained by Amin Derogar (@Derogaramin)",
             fontsize=7, ha="left", color="#777777")

    out = REPO / "maps" / "torbat-jam-context.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, format="svg", bbox_inches="tight")
    print(f"wrote {out}")


if __name__ == "__main__":
    geo_csv()
    context_map()
