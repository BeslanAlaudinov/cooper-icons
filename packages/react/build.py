"""Build the React entry points from the same SVGs and metadata as the CLI."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from framework_icons import iter_icons


def build():
    runtime = (HERE / "runtime.js").read_text(encoding="utf-8")
    esm = ['import { createElement, forwardRef } from "react"', runtime]
    cjs = ['"use strict"', 'const { createElement, forwardRef } = require("react")', runtime]
    types = [(HERE / "types.d.ts").read_text(encoding="utf-8")]
    for _, name, outline, bold, radii in iter_icons():
        args = [name, outline, bold, radii]
        payload = json.dumps(args, separators=(",", ":"), allow_nan=False)[1:-1]
        call = f"/*#__PURE__*/ createIcon({payload})"
        esm.append(f"export const {name} = {call}")
        cjs.append(f"exports.{name} = {call}")
        types.append(f"export declare const {name}: CooperIcon")
    dist = HERE / "dist"
    dist.mkdir(exist_ok=True)
    for ext, lines in (("js", esm), ("cjs", cjs), ("d.ts", types), ("d.cts", types)):
        (dist / f"index.{ext}").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (HERE / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    print(f"Built {len(types) - 1} React icons.")


if __name__ == "__main__":
    build()
