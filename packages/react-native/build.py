"""Create named exports and individual Metro entry points for React Native."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from framework_icons import iter_icons


def write(target, text):
    target.write_text(text + "\n", encoding="utf-8", newline="\n")


def build():
    dist = HERE / "dist"
    icons = HERE / "icons"
    dist.mkdir(exist_ok=True)
    icons.mkdir(exist_ok=True)
    index = ['"use strict"']
    types = [(HERE / "types.d.ts").read_text(encoding="utf-8")]
    names = set()
    for slug, name, outline, bold, radii in iter_icons():
        names.add(slug)
        payload = json.dumps([name, outline, bold, radii], separators=(",", ":"), allow_nan=False)
        write(icons / f"{slug}.js", f'module.exports = require("../runtime")({payload[1:-1]})')
        index.append(f'exports.{name} = require("../icons/{slug}")')
        types.append(f"export declare const {name}: CooperIcon")
    # Keep retired artwork out of new tarballs without deleting local files.
    stale = {p.stem for p in icons.glob("*.js")} - names
    if stale:
        raise ValueError(f"Unexpected generated icon files in {icons}: {sorted(stale)}")
    write(dist / "index.js", "\n".join(index))
    write(dist / "index.d.ts", "\n".join(types))
    write(dist / "icon.d.ts", 'import type { CooperIcon } from "./index"\ndeclare const Icon: CooperIcon\nexport default Icon')
    (HERE / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    print(f"Built {len(names)} React Native icons.")


if __name__ == "__main__":
    build()
