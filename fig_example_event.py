"""Figure 5.3: example event of 2 July 2019 with its bounding rectangle.

The camera images belong to GEOPRAEVENT AG and are not part of this
repository. Put the two images into images/ to run this script.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
FIG = ROOT / "figures"

RECT = (1942.3, 620.5, 769.2, 566.5)   # x, y, width, height (px), from the SVG
ZOOM = (1417, 204, 3237, 1604)         # crop shown in the panels (px)
COLOR = "#257de0"                      # sector 1

plt.rcParams.update({"font.family": "sans-serif",
                     "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
                     "font.size": 8, "savefig.dpi": 300, "pdf.fonttype": 42})
CM = 1 / 2.54

before = Image.open(IMAGES / "20190701T180341Z.jpg")
after = Image.open(IMAGES / "20190702T040343Z.jpg")
x0, y0, x1, y1 = ZOOM
rx, ry, rw, rh = RECT

fig, axes = plt.subplots(1, 2, figsize=(16 * CM, 6.1 * CM), gridspec_kw={"wspace": 0.03})
panels = [(before, "a", "1 July 2019, 18:03 UTC", (0, (3, 2))),
          (after, "b", "2 July 2019, 04:03 UTC", "-")]

for ax, (img, letter, time, linestyle) in zip(axes, panels):
    ax.imshow(img.crop(ZOOM))
    ax.add_patch(Rectangle((rx - x0, ry - y0), rw, rh, fill=False, ec=COLOR, lw=1.0, ls=linestyle))
    ax.text(0.015, 0.975, letter, transform=ax.transAxes, va="top", ha="left",
            fontsize=9, fontweight="bold",
            bbox={"boxstyle": "square,pad=0.25", "fc": "white", "ec": "none"})
    ax.text(0.985, 0.025, time, transform=ax.transAxes, va="bottom", ha="right",
            fontsize=7, color="white",
            bbox={"boxstyle": "square,pad=0.25", "fc": "black", "ec": "none", "alpha": 0.55})
    ax.set_xticks([])
    ax.set_yticks([])

# small overview of the whole image with the zoom window
inset = inset_axes(axes[0], width="34%", height="34%", loc="lower left", borderpad=0.4)
inset.imshow(after.reduce(8))
inset.add_patch(Rectangle((x0 / 8, y0 / 8), (x1 - x0) / 8, (y1 - y0) / 8,
                          fill=False, ec="white", lw=0.8))
inset.set_xticks([])
inset.set_yticks([])
for spine in inset.spines.values():
    spine.set_color("white")

fig.savefig(FIG / "fig_example_event.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig(FIG / "fig_example_event.png", bbox_inches="tight", pad_inches=0.02)
