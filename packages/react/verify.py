"""Compare every React layer and weight against the reference SVG export."""

import json
from build import HERE
from export import STYLES, WEIGHTS
from verify_markup import verify

RENDER = """
import { createElement } from "react"
import { renderToStaticMarkup } from "react-dom/server"
import * as icons from "@cooper-icons/react"
import { once } from "node:events"

const [variants, weights] = JSON.parse(process.argv[1])
for (const [name, Icon] of Object.entries(icons).sort()) {
  for (const variant of variants) {
    for (const weight of weights) {
      const svg = renderToStaticMarkup(createElement(Icon, {variant, weight, size:20, color:"#fc5028"}))
      if (!process.stdout.write(name + " " + svg + "\\n")) await once(process.stdout, "drain")
    }
  }
}
"""


if __name__ == "__main__":
    args = json.dumps([STYLES, list(map(float, WEIGHTS))])
    verify(["node", "--input-type=module", "-e", RENDER, args], HERE)
