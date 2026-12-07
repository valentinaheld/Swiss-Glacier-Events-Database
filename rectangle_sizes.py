"""Width and height of the bounding rectangles drawn in Affinity.

Each event rectangle was exported as an SVG file. Affinity stores the
rectangle inside nested groups with matrix() transforms, so the side
lengths are taken from the rectangle size times the length of the
combined matrix columns. This also works for rotated rectangles.

Output: data/weissmies/rectangle_sizes.csv
"""
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SVG_DIR = ROOT / "data" / "weissmies" / "rectangles"
OUT = ROOT / "data" / "weissmies" / "rectangle_sizes.csv"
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


def find_rect(element, m=(1, 0, 0, 1, 0, 0)):
    m = multiply(m, parse_matrix(element.get("transform")))
    if element.tag == NS + "rect":
        return element, m
    for child in element:
        found = find_rect(child, m)
        if found:
            return found
    return None


rows = []
for f in sorted(SVG_DIR.glob("*.svg")):
    if f.stem.endswith("_line"):
        continue
    rect, (a, b, c, d, _, _) = find_rect(ET.parse(f).getroot())
    rows.append({
        "image": f.stem,
        "width_px": round(math.hypot(a, b) * float(rect.get("width")), 1),
        "height_px": round(math.hypot(c, d) * float(rect.get("height")), 1),
        "rotation_deg": round(math.degrees(math.atan2(b, a)), 1),
    })

sizes = pd.DataFrame(rows)
sizes.to_csv(OUT, index=False)
print(sizes.to_string(index=False))
