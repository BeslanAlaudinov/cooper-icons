"""Compare every Vue SVG rendered on the server with the reference exporter."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))

from export import STYLES, WEIGHTS
from verify_markup import verify

RENDER = r"""
import { h } from "vue"
import { renderToString } from "vue/server-renderer"
import * as icons from "@cooper-icons/vue"
import { once } from "node:events"

const [variants, weights] = JSON.parse(process.argv[1])
for (const name of Object.keys(icons).sort()) {
  for (const variant of variants) {
    for (const weight of weights) {
      const svg = await renderToString(h(icons[name], {variant, weight, size:20, color:"#fc5028"}))
      if (!process.stdout.write(name + " " + svg + "\n")) await once(process.stdout, "drain")
    }
  }
}
"""

if __name__ == "__main__":
    args = json.dumps([STYLES, list(map(float, WEIGHTS))])
    verify(["node", "--input-type=module", "-e", RENDER, args], HERE)
