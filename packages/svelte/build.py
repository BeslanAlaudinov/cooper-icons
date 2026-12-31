"""Generate tree-shakeable Svelte 5 components from the shared SVG catalog."""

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
    return [[tag, {re.sub("[A-Z]", lambda m: "-" + m[0].lower(), key): value
                   for key, value in attrs.items()}] for tag, attrs in layers]


def build():
    dist = HERE / "dist"
    icons = dist / "icons"
    icons.mkdir(parents=True, exist_ok=True)
    names = set()
    (dist / "_Icon.svelte").write_text((HERE / "Icon.svelte").read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    (HERE / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    exports = []
    types = [(HERE / "types.d.ts").read_text(encoding="utf-8")]
    for slug, name, outline, bold, radii in iter_icons():
        names.add(slug)
        data = {"outline": svg_layers(outline), "bold": svg_layers(bold), "radii": radii}
        drawing = json.dumps(data, separators=(",", ":"), allow_nan=False)
        component = f"""<script module>
  const drawing = {drawing}
</script>

<script>
  import Icon from '../_Icon.svelte'
  let props = $props()
</script>

<Icon {{...props}} {{drawing}} />
"""
        (icons / f"{slug}.svelte").write_text(component, encoding="utf-8", newline="\n")
        exports.append(f'export {{ default as {name} }} from "./icons/{slug}.svelte"')
        types.append(f"export declare const {name}: CooperIcon")
    stale = {p.stem for p in icons.glob("*.svelte")} - names
    if stale:
        raise ValueError(f"Unexpected generated icon files in {icons}: {sorted(stale)}")
    direct = 'import type { CooperIcon } from "./index.js"\ndeclare const Icon: CooperIcon\nexport default Icon\n'
    (dist / "icon.d.ts").write_text(direct, encoding="utf-8", newline="\n")
    (dist / "index.js").write_text("\n".join(exports) + "\n", encoding="utf-8", newline="\n")
    (dist / "index.d.ts").write_text("\n".join(types) + "\n", encoding="utf-8", newline="\n")
    print(f"Built {len(exports)} Svelte icons.")


if __name__ == "__main__":
    build()
