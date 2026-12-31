"""Validate the SVG set and its metadata. Uses only Python's standard library."""

import json
import math
import re
from decimal import Decimal
from xml.etree import ElementTree as ET

from export import CATALOG, DEFAULT, NS, ROOT, STYLES, WEIGHTS, render

ALLOWED = {
    "id", "cx", "cy", "r", "d", "fill", "stroke", "stroke-width",
    "stroke-linecap", "stroke-linejoin", "clip-rule", "fill-rule",
}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def check_svg(file):
    raw = file.read_bytes()
    assert raw.isascii() and b"<!" not in raw and b"<?" not in raw, file
    root = ET.fromstring(raw)
    assert root.tag == f"{{{NS}}}svg" and len(root), file
    assert root.attrib == {"width": "24", "height": "24", "viewBox": "0 0 24 24"}, file
    assert len({layer.attrib["id"] for layer in root}) == len(root), file
    for layer in root:
        attrs = layer.attrib
        assert not len(layer) and attrs.keys() <= ALLOWED, file
        assert re.fullmatch(r"[a-zA-Z0-9_-]+", attrs["id"]), file
        if layer.tag == f"{{{NS}}}path":
            assert re.fullmatch(r"[Mm][MmLlHhVvCcSsQqTtAaZz0-9eE+., \-]+", attrs["d"]), file
        else:
            assert layer.tag == f"{{{NS}}}circle", file
            assert all(math.isfinite(float(attrs[k])) for k in ("cx", "cy", "r")), file
            assert float(attrs["r"]) > 0, file
        if "stroke" in attrs:
            assert attrs["stroke"] == "#18181B" and attrs["fill"] == "none", file
            assert 0.30 < float(attrs["stroke-width"]) < 24, file
        else:
            assert attrs["fill"] == "#18181B" and "stroke-width" not in attrs, file
        assert attrs.get("stroke-linecap") in (None, "butt", "round"), file
        assert attrs.get("stroke-linejoin") in (None, "round"), file
        assert all(attrs.get(k) in (None, "evenodd") for k in ("fill-rule", "clip-rule")), file
    return root


def signature(drawing):
    return tuple((node.tag, tuple(sorted((k, v) for k, v in node.items() if k != "id")))
                 for node in drawing)


def check_versions():
    versions = set()
    for package in ("react", "vue", "svelte", "react-native", "flutter"):
        folder = ROOT / "packages" / package
        if package == "flutter":
            spec = (folder / "pubspec.yaml").read_text(encoding="utf-8")
            version = re.search(r"^version: (\S+)", spec, re.M)[1]
        else:
            manifest = json.loads((folder / "package.json").read_bytes())
            assert manifest["name"] == f"@cooper-icons/{package}"
            version = manifest["version"]
            lock = json.loads((folder / "package-lock.json").read_bytes())
            assert version == lock["version"] == lock["packages"][""]["version"], package
        versions.add(version)
        readme = (folder / "README.md").read_text(encoding="utf-8")
        assert f"| `weight` | `{float(DEFAULT)}` |" in readme, package
    assert len(versions) == 1, versions


def main():
    if not __debug__:
        raise RuntimeError("Run checks without -O.")
    entries = json.loads(CATALOG.read_bytes(), object_pairs_hook=unique)
    assert entries and list(entries) == sorted(entries), "Keep IDs sorted"
    slug = re.compile("[a-z][a-z0-9]*(-[a-z0-9]+)*")
    categories = {entry["category"] for entry in entries.values()}
    assert all(slug.fullmatch(key) for key in categories)
    check_versions()
    assert DEFAULT == Decimal("1.50")
    labels = [entry["name"] for entry in entries.values()]
    assert len(set(labels)) == len(labels) and all(t and t == t.strip() for t in labels)
    seen = {style: {} for style in STYLES}
    for style in STYLES:
        names = {path.name for path in (ROOT / "icons" / style).iterdir()}
        expected = {key + ".svg" for key in entries}
        assert names == expected, (style, names ^ expected)
    for name, entry in entries.items():
        assert slug.fullmatch(name) and type(entry["shared"]) is bool, name
        assert entry.keys() <= {"name", "category", "keywords", "shared", "alsoIn", "variantOf", "radii"}, name
        assert set(entry.get("alsoIn", [])) <= categories - {entry["category"]}, name
        if "variantOf" in entry:
            assert entry["variantOf"] in entries and entry["variantOf"] != name, name
        words = entry["keywords"]
        assert words and len(set(words)) == len(words) and all(w and w.isascii() for w in words), name
        shapes = []
        for style in STYLES:
            drawing = check_svg(ROOT / "icons" / style / f"{name}.svg")
            if style == "outline" or entry["shared"]:
                widths = [Decimal(layer.get("stroke-width")) for layer in drawing if "stroke" in layer.attrib]
                assert widths or "radii" in entry, name
                assert all(w == DEFAULT for w in widths), name
            shape = signature(drawing)
            assert shape not in seen[style], (name, style, seen[style].get(shape))
            seen[style][shape] = name
            shapes.append(shape)
        assert entry["shared"] == (shapes[0] == shapes[1]), name
        if "radii" in entry:
            table = entry["radii"]
            assert entry["shared"] and set(table) == {f"{w:.2f}" for w in WEIGHTS}, name
            assert all(len(row) == len(drawing) and all(0 < r <= 12 for r in row)
                       for row in table.values()), name
            assert table[f"{DEFAULT:.2f}"] == [float(node.attrib["r"]) for node in drawing], name
        for weight in (WEIGHTS[0], WEIGHTS[-1]):
            svg = ET.fromstring(render(name, entry, "outline", weight=weight))
            assert all("id" not in node.attrib and Decimal(node.get("stroke-width", str(weight))) == weight
                       for node in svg), name
    print(f"Checked {len(entries)} icons in {len(categories)} categories and both styles.")


if __name__ == "__main__":
    main()
