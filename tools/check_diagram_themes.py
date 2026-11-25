"""Check embedded SVG themes and the dark palette's text contrast.

Uses Python's standard library. Browser rendering is reviewed separately.
"""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from theme_diagrams import BACKGROUND, DARK_FILLS, dark_paint, themed

ROOT = Path(__file__).resolve().parents[1]
checks = 0


def check(condition, message):
    global checks
    checks += 1
    assert condition, message


def luminance(value):
    if value == "white":
        value = "#ffffff"
    channels = [int(value[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in channels]
    return sum(a*b for a, b in zip(linear, (.2126, .7152, .0722)))


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high+.05)/(low+.05)


files = sorted((ROOT / "diagrams").rglob("*.svg"))
for path in files:
    text = path.read_text(encoding="utf-8")
    check(themed(text) == text, f"Theme styles missing or stale: {path.name}")
    svg = ET.fromstring(text)
    for node in svg.iter():
        for attribute in ("fill", "stroke"):
            value = node.get(attribute)
            if value is not None:
                dark = dark_paint(attribute, value)
                check(dark == "none" or dark.startswith("url(#")
                      or bool(re.fullmatch(r"#[0-9a-f]{6}", dark)),
                      f"Unresolved paint: {path.name}: {attribute}={value}")

# The approved text colours must contrast with the background and shaded faces.
# This is a palette check, not a claim to audit every possible layered overlap.
surfaces = {BACKGROUND} | {dark for light, dark in DARK_FILLS.items()
                          if luminance(light) > .65}
minimum = min(contrast(DARK_FILLS["#172b4d"], surface) for surface in surfaces)
for surface in surfaces:
    check(contrast(DARK_FILLS["#172b4d"], surface) >= 7, "Primary text contrast")
    check(contrast(DARK_FILLS["#364152"], surface) >= 4.5, "Secondary text contrast")
    check(contrast(DARK_FILLS["#145da0"], surface) >= 4.5, "Accent text contrast")
    check(contrast(DARK_FILLS["#b35c18"], surface) >= 4.5, "Warm accent contrast")

print(f"{checks} theme checks passed for {len(files)} SVGs; "
      f"minimum primary-text palette contrast {minimum:.2f}:1.")
