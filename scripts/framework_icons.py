"""Common SVG validation, component naming and layer data for framework builds."""

import json
import re

from check import check_svg
from export import CATALOG, DEFAULT, ROOT, WEIGHTS


def component_name(slug):
    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", slug):
        raise ValueError(f"Invalid icon ID: {slug}")
    return "".join(part.capitalize() for part in slug.split("-"))


def layers(slug, variant):
    drawing = check_svg(ROOT / "icons" / variant / f"{slug}.svg")
    result = []
    for layer in drawing:
        attrs = {}
        for name, value in layer.items():
            if name == "id":
                continue
            key = re.sub(r"-([a-z])", lambda m: m[1].upper(), name)
            attrs[key] = float(value) if key in {"strokeWidth", "r", "cx", "cy"} else value
        result.append([layer.tag.split("}")[-1], attrs])
    return result


def iter_icons():
    """Yield the ID, export name, Outline, optional Bold and optional dot radii."""
    if not __debug__:
        raise RuntimeError("Run the build without -O to validate SVG attributes.")
    if [int(w * 100) for w in WEIGHTS] != list(range(140, 201, 5)) or DEFAULT != WEIGHTS[2]:
        raise ValueError("Update the framework weight scale to match the catalog.")
    names = set()
    for slug, entry in json.loads(CATALOG.read_bytes()).items():
        name = component_name(slug)
        if name in names or name in {"CooperIcon", "CooperIconProps"}:
            raise ValueError(f"Duplicate component name: {name}")
        names.add(name)
        outline = layers(slug, "outline")
        bold = layers(slug, "bold")
        if entry["shared"] != (outline == bold):
            raise ValueError(f"Style mismatch for {slug}")
        table = entry.get("radii")
        radii = [table[f"{w:.2f}"] for w in WEIGHTS] if table else None
        yield slug, name, outline, None if entry["shared"] else bold, radii
