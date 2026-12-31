"""Build the Vue entry points from the shared SVG source."""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from framework_icons import iter_icons


def svg_layers(layers):
    if layers is None:
        return None
    # Vue's SVG renderer uses native attribute names, including stroke-width.
    return [[tag, {re.sub(r"[A-Z]", lambda m: "-" + m[0].lower(), key): value
                   for key, value in attrs.items()}] for tag, attrs in layers]


def build():
    runtime = (HERE / "runtime.js").read_text(encoding="utf-8")
    esm = ['import { h } from "vue"', runtime]
    cjs = ['"use strict"', 'const { h } = require("vue")', runtime]
    types = [(HERE / "types.d.ts").read_text(encoding="utf-8")]
    count = 0
    for _, name, outline, bold, radii in iter_icons():
        args = [name, svg_layers(outline), svg_layers(bold), radii]
        payload = json.dumps(args, separators=(",", ":"), allow_nan=False)[1:-1]
        call = f"/*#__PURE__*/ createIcon({payload})"
        esm.append(f"export const {name} = {call}")
        cjs.append(f"exports.{name} = {call}")
        types.append(f"export declare const {name}: CooperIcon")
        count += 1
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    for ext, lines in (("js", esm), ("cjs", cjs), ("d.ts", types), ("d.cts", types)):
        (dist / f"index.{ext}").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (HERE / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    print(f"Built {count} Vue icons.")


if __name__ == "__main__":
    build()
