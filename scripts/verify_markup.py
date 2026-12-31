"""Compare framework render streams to the SVG reference for both styles and all weights."""

import json
from decimal import Decimal
from subprocess import PIPE, Popen
from xml.etree import ElementTree as ET

from export import CATALOG, STYLES, WEIGHTS, render
from framework_icons import component_name


def signature(xml, size):
    root = ET.fromstring(xml)
    assert root.tag.split("}")[-1] == "svg"
    assert root.get("viewBox") == "0 0 24 24" and root.get("width") == root.get("height") == str(size)
    return [(e.tag.split("}")[-1], {
        k: Decimal(v) if k in {"cx", "cy", "r", "stroke-width"} else v
        for k, v in e.items() if not k.startswith("data-")
    }) for e in root]


def verify(command, cwd, *, size=20, color="#fc5028"):
    """Read one 'PascalName <svg ...>' line per render, ordered by name, style, weight."""
    if not __debug__:
        raise RuntimeError("Run checks without -O.")
    entries = json.loads(CATALOG.read_bytes())
    count = 0
    with Popen(command, cwd=cwd, stdout=PIPE, text=True, encoding="utf-8") as process:
        try:
            for slug in sorted(entries, key=component_name):
                for variant in STYLES:
                    for weight in WEIGHTS:
                        name, _, svg = process.stdout.readline().partition(" ")
                        assert name == component_name(slug), (name, slug)
                        reference = render(slug, entries[slug], variant, weight=weight, size=size, color=color)
                        assert signature(svg, size) == signature(reference, size), (slug, variant, weight)
                        count += 1
            assert not process.stdout.read() and process.wait() == 0
        except BaseException:
            process.kill()
            raise
    print(f"Matched {count} renders to the SVG source.")
    return count
