"""Check native SVG props against the CLI output for each submitted batch."""

import json
import re
import sys
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from export import CATALOG, render
from framework_icons import component_name


def expected_layer(layer):
    attrs = {}
    for key, value in layer.items():
        name = re.sub(r"-([a-z])", lambda m: m[1].upper(), key)
        attrs[name] = Decimal(value) if name in {"r", "cx", "cy", "strokeWidth"} else value
    return [layer.tag.split("}")[-1], attrs]


if __name__ == "__main__":
    entries = json.loads(CATALOG.read_bytes())
    ids = {component_name(slug): slug for slug in entries}
    if sys.argv[1:] == ["--names"]:
        print(json.dumps(list(ids)))
        sys.exit(0)
    for name, variant, w, layers in json.load(sys.stdin, parse_float=Decimal):
        slug = ids[name]
        svg = render(slug, entries[slug], variant, weight=Decimal(w) / 100, size=20, color="#fc5028")
        if layers != [expected_layer(layer) for layer in ET.fromstring(svg)]:
            raise ValueError(f"Native layer mismatch: {slug}, {variant}, {w}")
