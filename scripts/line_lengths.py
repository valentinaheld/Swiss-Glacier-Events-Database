"""Distance between the two peaks in each event image.

For every event image, a line from the left to the right peak was drawn
in Affinity and exported as <image>_line.svg. If the camera zoom had
changed, the length of this line would change too.

Output: data/weissmies/line_lengths.csv
"""
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SVG_DIR = ROOT / "data" / "weissmies" / "rectangles"
OUT = ROOT / "data" / "weissmies" / "line_lengths.csv"
NS = "{http://www.w3.org/2000/svg}"


def parse_matrix(text):
    if not text:
        return (1, 0, 0, 1, 0, 0)
    values = re.search(r"matrix\(([^)]*)\)", text).group(1)
    return tuple(float(v) for v in values.split(","))


def multiply(m1, m2):
    a1, b1, c1, d1, e1, f1 = m1
    a2, b2, c2, d2, e2, f2 = m2
    return (a1 * a2 + c1 * b2, b1 * a2 + d1 * b2,
            a1 * c2 + c1 * d2, b1 * c2 + d1 * d2,
            a1 * e2 + c1 * f2 + e1, b1 * e2 + d1 * f2 + f1)


def apply(m, x, y):
    a, b, c, d, e, f = m
    return a * x + c * y + e, b * x + d * y + f


def find_line(element, m=(1, 0, 0, 1, 0, 0)):
    """Return the two end points of the first path or line element."""
    m = multiply(m, parse_matrix(element.get("transform")))
    if element.tag == NS + "path":
        nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", element.get("d"))]
        return apply(m, *nums[:2]), apply(m, *nums[-2:])
    if element.tag == NS + "line":
        p = [float(element.get(k)) for k in ("x1", "y1", "x2", "y2")]
        return apply(m, *p[:2]), apply(m, *p[2:])
    for child in element:
        found = find_line(child, m)
        if found:
            return found
    return None


rows = []
for f in sorted(SVG_DIR.glob("*_line.svg")):
    (x1, y1), (x2, y2) = find_line(ET.parse(f).getroot())
    rows.append({"image": f.stem.removesuffix("_line"),
                 "line_px": round(math.hypot(x2 - x1, y2 - y1), 1)})

lines = pd.DataFrame(rows)
lines.to_csv(OUT, index=False)

mean = lines["line_px"].mean()
max_dev = (lines["line_px"] - mean).abs().max() / mean
print(lines.to_string(index=False))
print(f"\nmean {mean:.1f} px, largest deviation from the mean: {100 * max_dev:.2f} %")
