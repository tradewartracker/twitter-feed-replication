"""Replicate the five charts posted on 17 Dec 2026 about US import prices: all
imports excluding petroleum, capital goods with and without computers and
semiconductors, computers and semiconductors, and import prices by origin for
chips and electronic components (NAICS 3344) and all electronics (NAICS 334).

Requires only pandas and matplotlib. Run from this folder:

    python make_charts.py

It reads data.csv and writes five PNGs (chart_1_all_imports_ex_petroleum.png,
chart_2_capital_goods.png, chart_3_computers_and_semiconductors.png,
chart_4_chips_by_origin.png, chart_5_electronics_by_origin.png) into the
current folder, overwriting the shipped copies. They should come out identical.

Data: US Bureau of Labor Statistics import price indexes (International Price
Program), monthly, not seasonally adjusted, rebased here so that the average of
2024 = 100.
"""
import math

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
from matplotlib.lines import Line2D
from matplotlib.offsetbox import AnchoredOffsetbox, DrawingArea, HPacker, TextArea, VPacker

BASE = "2024"                               # the average of this year = 100
X_START = pd.Timestamp("2010-01-01")        # charts 1 to 3; data.csv starts in 2006
ORIGIN_START = pd.Timestamp("2019-01-01")   # charts 4 and 5: every chip series exists from here
FOOT = "tradewartracker.com  ·  Source: US Bureau of Labor Statistics"
YLABEL = "Import price index, 2024 average = 100"

# palette for series that are not countries
BLACK, BLUE, RED = "black", "darkblue", "#8B0000"
LINE = dict(lw=3.5, alpha=0.9)
# dashed vertical rules: (date, colour, label, side of the rule the label sits on)
EVENTS = [
    ("2018-07-01", "red",  "2018 China tariffs", "left"),   # left, to stay clear of the COVID rule
    ("2020-02-01", "blue", "COVID shock",        "right"),
    ("2025-01-01", "red",  "2025 tariff era",    "right"),
]

# charts 4 and 5. BLS origin code: (name, colour, members as BLS defines the group)
ORIGINS = {
    "OAS":   ("Asian NICs", BLUE, "Hong Kong, Singapore, South Korea, Taiwan"),
    "PRIM":  ("Pacific Rim", BLACK, "Asian NICs plus China, Japan, Malaysia, Philippines, Indonesia,\n"
                                    "Australia, New Zealand, Brunei, Macao, Papua New Guinea"),
    "ASEAN": ("ASEAN", "#ff7f0e", "Vietnam, Malaysia, Thailand, Singapore, Philippines, Indonesia,\n"
                                  "Cambodia, Brunei, Laos, Myanmar"),
    "INDUS": ("Industrialized countries", "#9467bd", "Western Europe, Canada, Japan, Australia,\n"
                                                     "New Zealand, South Africa"),
    "MEX":   ("Mexico", "#006847", ""),      # the two countries draw in a flag colour
    "CHN":   ("China", "#DE2910", ""),
}


# ----------------------------------------------------------------------------- #
# helpers
# ----------------------------------------------------------------------------- #
def yoy(s):
    """Percent change on the same month a year earlier; NaN if that month is missing."""
    s = s.dropna()
    prior = s.get(s.index[-1] - pd.DateOffset(months=12))
    return 100 * (s.iloc[-1] / prior - 1) if prior else float("nan")


def apply_style(ax, latest, x_start=X_START):
    """The house style (tradewartracker.com charts): white background, light
    grid, a dashed rule at each event inside the window, six months of runway
    after the last point."""
    ax.set_facecolor("#ffffff"); ax.figure.set_facecolor("#ffffff")
    ax.grid(True, alpha=0.3, linewidth=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    x_end = latest + pd.DateOffset(months=6)
    for date, color, label, side in EVENTS:
        d = pd.Timestamp(date)
        if not x_start <= d <= x_end:
            continue
        ax.axvline(d, color=color, alpha=0.55, lw=1.8, ls=(0, (6, 4)), zorder=0)
        ax.annotate(label, xy=(d, 1), xycoords=("data", "axes fraction"),
                    xytext=(4 if side == "right" else -4, -4), textcoords="offset points",
                    fontsize=7.5, color=color, alpha=0.75, va="top", zorder=0,
                    ha="left" if side == "right" else "right")
    ax.set_xlim(x_start, x_end)
    ax.xaxis.set_major_locator(mdates.YearLocator(1 if x_end.year - x_start.year <= 8 else 2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: f"{v:,.0f}"))


def label_dys(ax, ends, fontsize=9, nlines=2, pad=3):
    """Vertical nudges, in points, so two-line end-of-line labels do not overprint."""
    k = 72 / ax.figure.dpi
    h = nlines * fontsize * 1.25 + pad
    ys = [ax.transData.transform((0, y))[1] * k for y in ends]
    placed, prev = {}, None
    for i in sorted(range(len(ys)), key=lambda i: ys[i]):
        prev = ys[i] if prev is None else max(ys[i], prev + h)
        placed[i] = prev
    return [placed[i] - ys[i] for i in range(len(ys))]


def spread(ys, gap):
    """Move labels apart (points), as little as possible, until each pair is `gap` apart."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    pos = [ys[i] for i in order]
    for _ in range(200):
        for j in range(1, len(pos)):
            short = gap - (pos[j] - pos[j - 1])
            if short > 0:
                pos[j - 1] -= short / 2; pos[j] += short / 2
    out = [0.0] * len(ys)
    for j, i in enumerate(order):
        out[i] = pos[j] - ys[i]
    return out


# ----------------------------------------------------------------------------- #
# charts
# ----------------------------------------------------------------------------- #
def price_chart(idx, lines, title, name, legend_loc="upper left"):
    """Charts 1 to 3. lines = [(series id, legend label, colour)]. Each line is
    labelled at its last point with the index and the change on a year earlier."""
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    ax.axhline(100, color="#999999", lw=0.8, ls=":", zorder=0)
    data = [idx[sid].dropna() for sid, _, _ in lines]
    for s, (_, label, color) in zip(data, lines):
        ax.plot(s.index, s.values, color=color, label=label, **LINE)
    apply_style(ax, max(s.index[-1] for s in data))
    shown = pd.concat([s[s.index >= X_START] for s in data])
    span = shown.max() - shown.min()
    ax.set_ylim(shown.min() - 0.08 * span, shown.max() + 0.14 * span)   # headroom for the event labels
    ax.set_ylabel(YLABEL, fontsize=9)
    ax.set_title(title, fontsize=12, fontweight="bold", loc="left")
    if len(lines) > 1:
        ax.legend(loc=legend_loc, fontsize=9, frameon=False)
    fig.text(0.99, 0.01, FOOT, ha="right", va="bottom", fontsize=7, color="#999999")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    for s, (_, _, color), dy in zip(data, lines, label_dys(ax, [s.iloc[-1] for s in data])):
        g = yoy(s)
        text = f"{s.iloc[-1]:.1f}" + (f"\n{g:+.1f}% YoY" if math.isfinite(g) else "")
        ax.annotate(text, xy=(s.index[-1], s.iloc[-1]), xytext=(8, dy),
                    textcoords="offset points", fontsize=9, fontweight="bold",
                    color=color, va="center", zorder=5)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(name, facecolor=fig.get_facecolor())
    plt.close(fig)
    print("wrote", name)


def origin_chart(idx, naics, codes, title, name, headroom):
    """Charts 4 and 5. One line per origin for one NAICS industry, with the
    countries in each BLS group listed in the key inside the chart."""
    data = {c: idx[f"EIUCO{c}Z{naics}"].dropna().loc[ORIGIN_START:] for c in codes}
    codes = sorted(codes, key=lambda c: -data[c].iloc[-1])          # key in the order the lines finish

    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    ax.axhline(100, color="#999999", lw=0.8, ls=":", zorder=0)
    for c in reversed(codes):
        ax.plot(data[c].index, data[c].values, color=ORIGINS[c][1], **LINE)
    apply_style(ax, max(s.index[-1] for s in data.values()), ORIGIN_START)
    lo, hi = min(s.min() for s in data.values()), max(s.max() for s in data.values())
    ax.set_ylim(lo - 0.08 * (hi - lo), hi + headroom * (hi - lo))
    ax.set_ylabel(YLABEL, fontsize=9)
    ax.set_title(title, fontsize=12, fontweight="bold", loc="left")

    rows = []
    for c in codes:
        name_c, color, members = ORIGINS[c]
        swatch = DrawingArea(20, 8)
        swatch.add_artist(Line2D([0, 20], [4, 4], color=color, lw=3.5, alpha=0.9))
        text = [TextArea(name_c, textprops=dict(color=color, fontsize=9, fontweight="bold"))]
        if members:
            text.append(TextArea(members, textprops=dict(color="#444444", fontsize=7.5, linespacing=1.15)))
        rows.append(HPacker(children=[swatch, VPacker(children=text, align="left", pad=0, sep=2)],
                            align="top", pad=0, sep=7))
    key = AnchoredOffsetbox(loc="upper left", child=VPacker(children=rows, align="left", pad=0, sep=5),
                            frameon=True, pad=0.3, borderpad=0, bbox_to_anchor=(0.01, 0.94),
                            bbox_transform=ax.transAxes)
    key.patch.set(facecolor="white", edgecolor="none"); key.set_zorder(4)
    ax.add_artist(key)

    fig.text(0.99, 0.01, FOOT, ha="right", va="bottom", fontsize=7, color="#999999")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    k = 72 / fig.dpi
    ys = [ax.transData.transform((0, data[c].iloc[-1]))[1] * k for c in codes]
    for c, dy in zip(codes, spread(ys, 13)):
        s, g = data[c], yoy(data[c])
        text = f"{s.iloc[-1]:.1f}" + (f" ({g:+.1f}% YoY)" if math.isfinite(g) else "")
        ax.annotate(text, xy=(s.index[-1], s.iloc[-1]), xytext=(8, dy), textcoords="offset points",
                    fontsize=9, fontweight="bold", color=ORIGINS[c][1], va="center", zorder=5)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(name, facecolor=fig.get_facecolor())
    plt.close(fig)
    print("wrote", name)


def rebased(df, chart):
    """The BLS indexes one chart draws, month x series, rebased so that the
    average of 2024 = 100 (the same numbers as the index_2024_100 column)."""
    wide = (df[df["chart"] == chart]
            .pivot(index="month", columns="series_id", values="bls_index").sort_index().astype(float))
    return 100 * wide / wide.loc[BASE].mean()


def main():
    df = pd.read_csv("data.csv", float_precision="round_trip")
    df["month"] = pd.to_datetime(df["month"])

    price_chart(rebased(df, 1), [("EIUIREXPET", "All imports excluding petroleum", BLACK)],
                "All imports excluding petroleum — US import prices",
                "chart_1_all_imports_ex_petroleum.png")
    price_chart(rebased(df, 2), [("EIUIR2", "Capital goods, excluding autos", BLUE),
                                 ("EIUIR2EXCOM", "Also excluding computers and semiconductors", RED)],
                "Capital goods — US import prices, with and without computers and semiconductors",
                "chart_2_capital_goods.png")
    price_chart(rebased(df, 3), [("EIUIR213COM", "Computers, peripherals and accessories", RED),
                                 ("EIUIR21320", "Semiconductors", BLUE)],
                "Computers and semiconductors — US import prices",
                "chart_3_computers_and_semiconductors.png", legend_loc="lower left")
    origin_chart(rebased(df, 4), "3344", ["OAS", "PRIM", "ASEAN", "INDUS"],
                 "Chips and electronic components (NAICS 3344) — US import prices by origin",
                 "chart_4_chips_by_origin.png", headroom=0.12)
    origin_chart(rebased(df, 5), "334", ["OAS", "PRIM", "ASEAN", "INDUS", "MEX", "CHN"],
                 "All electronics (NAICS 334) — US import prices by origin",
                 "chart_5_electronics_by_origin.png", headroom=0.45)


if __name__ == "__main__":
    main()
