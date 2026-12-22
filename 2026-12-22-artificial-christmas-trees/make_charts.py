"""Replicate the two charts in the 22 Dec 2026 post on artificial Christmas trees:
the number of trees the US imported, as a running total through each calendar
year from 2023 to 2026, and the effective tariff rate on them, from all sources
and from China.

Requires only pandas and matplotlib. Run from this folder:

    python make_charts.py

It reads data.csv and writes two PNGs (chart_1_trees_cumulative.png,
chart_2_tariff_all_sources_vs_china.png) into the current folder, overwriting
the shipped copies. They should come out identical.

Data: US Census Bureau monthly imports (FT900 / USA Trade Online) of two HTS10
lines, summed: artificial Christmas trees of plastics (9505.10.40.10) and of
other materials (9505.10.50.10). Quantity = number of trees, value = customs
value, duties = calculated duties.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker

X_START_TARIFF = pd.Timestamp("2024-01-01")  # chart 2: nothing happens before 2025
X_PAD_MONTHS = 6                             # runway after the last month so the end labels fit
# dashed vertical rule on chart 2: (date, colour, label)
EVENTS = [(pd.Timestamp("2025-01-01"), "red", "2025 tariff era")]
LW, ALPHA = 3.5, 0.9

ALL, CHINA = "All sources", "China"
# chart 2: the aggregate draws black, China its flag red
PAIR = [(ALL, "black"), (CHINA, "#DE2910")]
# chart 1: one line per calendar year, (colour, line width); the latest year is the heavy one
YEARS = {2023: ("#999999", 2.4), 2024: ("#555555", 2.4), 2025: ("#8B0000", 2.4), 2026: ("darkblue", LW)}
# chart 1: end-label nudges in points, where two years finish close together
NUDGE = {2023: -7, 2024: 7, 2026: -12}
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# ----------------------------------------------------------------------------- #
# the house style (tradewartracker.com charts)
# ----------------------------------------------------------------------------- #
def style(ax, latest, x_start, kind=None):
    """Monthly time-series axes: white background, light grid, a dashed rule at
    each event, yearly ticks, six months of runway after the last point."""
    ax.set_facecolor("#ffffff")
    ax.figure.set_facecolor("#ffffff")
    ax.grid(True, alpha=0.3, linewidth=0.6)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    x_end = latest + pd.DateOffset(months=X_PAD_MONTHS)
    for t, color, label in EVENTS:
        ax.axvline(t, color=color, alpha=0.55, lw=1.8, ls=(0, (6, 4)), zorder=0)
        ax.annotate(label, xy=(t, 1), xycoords=("data", "axes fraction"),
                    xytext=(4, -4), textcoords="offset points",
                    fontsize=7.5, color=color, alpha=0.75, ha="left", va="top", zorder=0)
    ax.set_xlim(x_start, x_end)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    if kind == "percent":
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f"{x:.0f}%"))


def end_label(ax, x, y, color, text, fontsize=11, dy=0.0):
    """Bold, colour-matched label at the end of a line; dy nudges it (points)."""
    ax.annotate(text, xy=(x, y), xytext=(8, dy), textcoords="offset points",
                fontsize=fontsize, fontweight="bold", color=color, alpha=1.0,
                va="center", zorder=5)


def end_labels(ax, latest, items, fontsize=9):
    """End-of-line labels, nudged apart where they would overprint and kept
    above the x-axis. items = [(y, color, text)]; call once the y-limits are
    final."""
    x = mdates.date2num(latest)
    to_pt = 72.0 / ax.figure.dpi
    floor = ax.transData.transform((x, ax.get_ylim()[0]))[1] * to_pt
    rows = sorted(([ax.transData.transform((x, y))[1] * to_pt, y, c, t] for y, c, t in items),
                  key=lambda r: r[0])
    pos = [r[0] for r in rows]
    half = [0.62 * fontsize * (r[3].count("\n") + 1) for r in rows]   # half-height of each label, points
    pos[0] = max(pos[0], floor + half[0] + 1.5)
    for i in range(1, len(pos)):
        pos[i] = max(pos[i], pos[i - 1] + half[i] + half[i - 1] + 1.5)
    for (p0, y, c, t), p in zip(rows, pos):
        end_label(ax, latest, y, c, t, fontsize=fontsize, dy=p - p0)


def finish(fig, ax, title, name, legend=True):
    ax.set_title(title, fontsize=12, fontweight="bold", loc="left")
    if legend:
        ax.legend(loc="upper left", fontsize=9, frameon=False)
    fig.text(0.99, 0.01, "tradewartracker.com  ·  Source: US Census Bureau",
             ha="right", va="bottom", fontsize=7, color="#999999")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(name, facecolor=fig.get_facecolor())
    plt.close(fig)
    print("wrote", name)


# ----------------------------------------------------------------------------- #
# charts
# ----------------------------------------------------------------------------- #
def chart_1(trees, latest, name):
    """Number of trees from all sources, as a running total from January to
    December of each calendar year, so the current year reads against the same
    months of earlier years. The latest year stops at the latest month."""
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    ax.set_facecolor("#ffffff"); fig.set_facecolor("#ffffff")
    ax.grid(True, alpha=0.3, linewidth=0.6)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for y, (color, lw) in YEARS.items():
        c = trees[str(y)].cumsum()
        c.index = c.index.month
        ax.plot(c.index, c.values, color=color, lw=lw, alpha=ALPHA, zorder=3 if y == latest.year else 2)
        partial = c.index.max() < 12
        label = (f"{y} to {latest:%b}: {c.iloc[-1] / 1e6:.1f}M" if partial
                 else f"{y}: {c.iloc[-1] / 1e6:.1f}M")
        end_label(ax, c.index.max(), float(c.iloc[-1]), color, label,
                  fontsize=10 if y == latest.year else 9, dy=NUDGE.get(y, 0))
    ax.set_xlim(1, 13.9)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(MONTH_NAMES)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, p: f"{v / 1e6:.0f}M"))
    ax.set_ylim(0, 26e6)
    finish(fig, ax, "Artificial Christmas trees — US imports, cumulative by calendar year (number of trees)",
           name, legend=False)


def chart_2(imports, duties, latest, name):
    """Effective tariff rate (calculated duties / customs value) on the two
    lines together, from all sources and from China, from January 2024."""
    rate = 100 * duties / imports
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=150)
    for e, color in PAIR:
        x = rate[e]["2024-01-01":]
        ax.plot(x.index, x.values, color=color, lw=LW, alpha=ALPHA, label=e)
    style(ax, latest, X_START_TARIFF, "percent")
    ax.set_ylim(bottom=0)
    end_labels(ax, latest, [(float(rate[e].iloc[-1]), color, f"{rate[e].iloc[-1]:.1f}%") for e, color in PAIR],
               fontsize=10)
    finish(fig, ax, "Artificial Christmas trees (HS 9505.10.40.10, 9505.10.50.10) — effective tariff rate", name)


def main():
    df = pd.read_csv("data.csv", float_precision="round_trip")
    df["month"] = pd.to_datetime(df["month"])
    latest = df["month"].max()
    trees = df.pivot(index="month", columns="source", values="trees").sort_index().astype(float)
    imports = df.pivot(index="month", columns="source", values="imports_usd").sort_index().astype(float)
    duties = df.pivot(index="month", columns="source", values="duties_usd").sort_index().astype(float)

    chart_1(trees[ALL], latest, "chart_1_trees_cumulative.png")
    chart_2(imports, duties, latest, "chart_2_tariff_all_sources_vs_china.png")


if __name__ == "__main__":
    main()
