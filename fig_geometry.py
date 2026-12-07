"""Figure 6.5: late-summer images from 2019, 2023 and 2026.

The camera images belong to GEOPRAEVENT AG and are not part of this
repository. Put the three images into images/ to run this script.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
FIG = ROOT / "figures"

PANELS = {"2019-08-01.jpg": "(a) 1 August 2019",
          "2023-08-02.jpg": "(b) 2 August 2023",
          "2026-08-01.jpg": "(c) 1 August 2026"}
PANEL_PX = 1400   # width of each image in the PDF

plt.rcParams.update({"font.family": "sans-serif",
                     "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
                     "font.size": 8, "pdf.fonttype": 42})
CM = 1 / 2.54

fig_w, gap, title_h = 16 * CM, 0.15 * CM, 0.45 * CM
panel_w = (fig_w - 2 * gap) / 3
w0, h0 = Image.open(IMAGES / next(iter(PANELS))).size
panel_h = panel_w * h0 / w0
fig = plt.figure(figsize=(fig_w, panel_h + title_h))

for i, (file, title) in enumerate(PANELS.items()):
    img = Image.open(IMAGES / file).convert("RGB")
    img = img.resize((PANEL_PX, round(PANEL_PX * h0 / w0)), Image.LANCZOS)
    ax = fig.add_axes([i * (panel_w + gap) / fig_w, 0, panel_w / fig_w, panel_h / fig.get_figheight()])
    ax.imshow(np.asarray(img))
    ax.set_axis_off()
    ax.set_title(title, loc="left", fontsize=8, pad=3)

fig.savefig(FIG / "fig_geometry.pdf", dpi=300)
