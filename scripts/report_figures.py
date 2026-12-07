"""Figures 6.1 to 6.4 of the report.

Run after event_volumes.py and weather_comparison.py.
Each figure is saved as PDF and PNG in figures/.
"""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "data" / "weissmies" / "events.csv"
PROC = ROOT / "data" / "weather" / "processed"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8.5,
    "axes.titlesize": 9,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "axes.linewidth": 0.6,
    "axes.edgecolor": "0.25",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": "0.88",
    "grid.linewidth": 0.5,
    "xtick.color": "0.25",
    "ytick.color": "0.25",
    "legend.frameon": False,
    "legend.fontsize": 8,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "pdf.fonttype": 42,
})
CM = 1 / 2.54
WIDTH = 16 * CM   # text width of the report
GREY = "0.45"
SECTORS = {1: {"color": "#257de0", "marker": "o", "label": "Sector 1"},
           2: {"color": "#f47230", "marker": "s", "label": "Sector 2"}}
YEARS = np.arange(2018, 2027)
MONTHS = np.arange(1, 13)


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}")
    plt.close(fig)


def stacked_bars(ax, table, x, labels=True, fmt="{:.0f}", offset=0.25):
    bottom = np.zeros(len(x))
    for s, style in SECTORS.items():
        ax.bar(x, table[s].values, bottom=bottom, width=0.72, color=style["color"],
               edgecolor="white", linewidth=0.8, label=style["label"])
        bottom += table[s].values
    if labels:
        for xi, total in zip(x, bottom):
            if total > 0:
                ax.text(xi, total + offset, fmt.format(total), ha="center",
                        va="bottom", fontsize=7.5, color=GREY)


def per_year_and_month(value=None):
    """Event counts (value=None) or summed values per year and per month."""
    def table(by, index):
        if value is None:
            t = pd.crosstab(ev[by], ev["sector"])
        else:
            t = ev.pivot_table(index=by, columns="sector", values=value, aggfunc="sum")
        return t.reindex(index=index, columns=list(SECTORS), fill_value=0).fillna(0)
    return table("year", YEARS), table("month", MONTHS)


ev = pd.read_csv(EVENTS, encoding="utf-8-sig", parse_dates=["date_min"])
ev["year"] = ev["date_min"].dt.year
ev["month"] = ev["date_min"].dt.month

# Figure 6.1: number of events per year and month
by_year, by_month = per_year_and_month()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 5.5 * CM),
                               gridspec_kw={"width_ratios": [11, 10], "wspace": 0.22})
stacked_bars(ax1, by_year, YEARS)
stacked_bars(ax2, by_month, MONTHS, labels=False)
ax1.set(ylabel="Number of events", xlabel="Year (20..)", ylim=(0, 13.5), title="(a) Per year")
ax2.set(xlabel="Month", ylim=(0, 6.75), yticks=range(0, 7, 2), title="(b) Per month")
ax1.set_xticks(YEARS, [str(y)[2:] for y in YEARS])
ax2.set_xticks(MONTHS, list("JFMAMJJASOND"))
ax2.legend(loc="upper right")
for ax in (ax1, ax2):
    ax.tick_params(axis="x", length=0)
save(fig, "fig_event_timing")

# Figure 6.2: estimated volume of each event
fig, ax = plt.subplots(figsize=(WIDTH, 6.5 * CM))
ax.axvspan(pd.Timestamp("2019-08-01"), pd.Timestamp("2021-01-01"), color="0.95", lw=0, zorder=0)
ax.text(pd.Timestamp("2020-04-15"), 1.3e3, "no events\nrecorded", ha="center",
        va="bottom", fontsize=7.5, color=GREY)
ax.axhline(30_000, color=GREY, lw=0.7, ls=(0, (4, 3)), zorder=1)
ax.text(pd.Timestamp("2026-07-15"), 31_500, "30,000 m³: ski area threshold",
        ha="right", va="bottom", fontsize=7.5, color=GREY)
for s, style in SECTORS.items():
    d = ev[ev["sector"] == s]
    ax.vlines(d["date_min"], d["vol_min_m3"], d["magnitude_vol_m3"],
              color=style["color"], lw=1.2, alpha=0.6, zorder=2)
    ax.scatter(d["date_min"], d["magnitude_vol_m3"], s=22, color=style["color"],
               marker=style["marker"], edgecolor="white", linewidth=0.6,
               label=style["label"], zorder=3)
ref = ev.loc[ev["magnitude_vol_m3"].idxmax()]
ax.annotate("reference event\n2 July 2019", xy=(ref["date_min"], ref["magnitude_vol_m3"]),
            xytext=(12, -4), textcoords="offset points", fontsize=7.5, color=GREY, va="center")
ax.set_yscale("log")
ax.set_ylim(1e3, 3e5)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.yaxis.set_minor_formatter(plt.NullFormatter())
ax.set_ylabel("Estimated volume (m³)")
ax.set_xlim(pd.Timestamp("2018-05-01"), pd.Timestamp("2026-08-01"))
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.legend(loc="upper right", ncol=2, handletextpad=0.3, columnspacing=1.2)
save(fig, "fig_volume_over_time")

# Figure 6.3: total volume per year and month
ev["vol_k"] = ev["magnitude_vol_m3"] / 1000
by_year, by_month = per_year_and_month("vol_k")
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(WIDTH, 5.5 * CM), sharey=True,
                               gridspec_kw={"width_ratios": [11, 10], "wspace": 0.22})
stacked_bars(ax1, by_year, YEARS, offset=6)
stacked_bars(ax2, by_month, MONTHS, offset=6)
ax1.set(ylabel="Total estimated volume (10³ m³)", xlabel="Year (20..)", ylim=(0, 400),
        title="(a) Per year")
ax2.set(xlabel="Month", title="(b) Per month")
ax2.tick_params(axis="y", labelleft=True)
ax1.set_xticks(YEARS, [str(y)[2:] for y in YEARS])
ax2.set_xticks(MONTHS, list("JFMAMJJASOND"))
ax2.legend(loc="upper left")
for ax in (ax1, ax2):
    ax.tick_params(axis="x", length=0)
save(fig, "fig_volume_timing")

# Figure 6.4: weather before the events as percentiles
pct = pd.read_csv(PROC / "events_weather_percentiles.csv", index_col=0)
windows = [3, 10, 30, 90]
panels = [("T_mean", "(a) Temperature"), ("PDD", "(b) Melt (PDD)"),
          ("precip", "(c) Precipitation"), ("sunshine", "(d) Sunshine")]
rng = np.random.default_rng(1)
fig, axes = plt.subplots(1, 4, figsize=(WIDTH, 6 * CM), sharey=True,
                         gridspec_kw={"wspace": 0.12})
for ax, (var, title) in zip(axes, panels):
    data = [pct[f"{var}_{n}d"].dropna().values for n in windows]
    ax.axhspan(25, 75, color="0.96", lw=0, zorder=0)
    ax.axhline(50, color=GREY, lw=0.7, ls=(0, (4, 3)), zorder=1)
    line = {"color": "0.35", "lw": 0.7}
    ax.boxplot(data, positions=range(4), widths=0.5, showfliers=False,
               medianprops={"color": "0.15", "lw": 1.2},
               boxprops=line, whiskerprops=line, capprops=line)
    for i, values in enumerate(data):
        ax.scatter(i + rng.uniform(-0.15, 0.15, len(values)), values, s=7,
                   color="#257de0", alpha=0.55, lw=0, zorder=3)
    ax.set_xticks(range(4), [str(n) for n in windows])
    ax.tick_params(axis="x", length=0)
    ax.set_title(title, fontsize=8.5)
    ax.set_ylim(-3, 103)
axes[0].set_yticks([0, 25, 50, 75, 100])
axes[0].set_ylabel("Percentile relative to\nsame season (%)")
fig.supxlabel("Time window before event (days)", fontsize=8.5, y=-0.02)
save(fig, "fig_weather_percentiles")

print("figures saved to", FIG)
