"""Write a standalone or inline-ready Cooper icon to standard output."""

import argparse
import json
import re
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "packages/core/catalog.json"
STYLES = ("outline", "bold")
WEIGHTS = tuple(Decimal(i) / 100 for i in range(140, 201, 5))
DEFAULT = Decimal("1.70")
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)


def render(name, entry, style, *, weight=DEFAULT, size=24, color="currentColor"):
    """Keep local differences in stroke width, including shared drawings."""
    drawing = ET.parse(ROOT / "icons" / style / f"{name}.svg").getroot()
    drawing.set("width", str(size))
    drawing.set("height", str(size))
    adjustable = weight != DEFAULT and (style == "outline" or entry["shared"])
    radii = entry.get("radii", {}).get(f"{weight:.2f}")
    for i, layer in enumerate(drawing):
        # Layer names are useful in an editor, but repeated IDs break inline SVG.
        layer.attrib.pop("id", None)
        for key in ("stroke", "fill"):
            if layer.get(key) == "#18181B":
                layer.set(key, color)
        if adjustable and "stroke-width" in layer.attrib:
            width = Decimal(layer.get("stroke-width")) + weight - DEFAULT
            layer.set("stroke-width", format(width.normalize(), "f"))
        if adjustable and radii:
            layer.set("r", str(radii[i]))
    return ET.tostring(drawing, encoding="unicode")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Icon ID, for example arrow-right")
    parser.add_argument("--style", choices=STYLES, default="outline")
    parser.add_argument("--size", type=int, default=24, help="Positive size in pixels")
    parser.add_argument("--color", default="currentColor", help="currentColor or #RRGGBB")
    parser.add_argument("--weight", type=Decimal, default=DEFAULT,
                        help="1.40 to 2.00 in 0.05 steps (default 1.70)")
    args = parser.parse_args()
    entry = json.loads(CATALOG.read_bytes()).get(args.name)
    if entry is None:
        parser.error("Unknown icon. See packages/core/catalog.json for valid IDs.")
    if args.size < 1:
        parser.error("Size must be positive.")
    if args.color != "currentColor" and not re.fullmatch(r"#[a-fA-F0-9]{6}", args.color):
        parser.error("Use currentColor or a six-digit hex color.")
    if not args.weight.is_finite() or args.weight not in WEIGHTS:
        parser.error("Use a weight from 1.40 to 2.00 in steps of 0.05.")
    if args.style == "bold" and not entry["shared"] and args.weight != DEFAULT:
        parser.error("This Bold drawing has a fixed weight. Try Outline.")
    print(render(args.name, entry, args.style, weight=args.weight, size=args.size, color=args.color))


if __name__ == "__main__":
    main()
