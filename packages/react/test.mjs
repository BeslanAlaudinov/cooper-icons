import assert from "node:assert/strict"
import { createRequire } from "node:module"
import test from "node:test"
import { createElement } from "react"
import { renderToStaticMarkup } from "react-dom/server"
import * as icons from "@cooper-icons/react"

const render = (Icon, props) => renderToStaticMarkup(createElement(Icon, props))

test("ES modules and CommonJS provide the same icons", () => {
  const cjs = createRequire(import.meta.url)("@cooper-icons/react")
  assert.deepEqual(Object.keys(cjs).sort(), Object.keys(icons).sort())
  for (const [name, Icon] of Object.entries(icons)) {
    assert.equal(Icon.displayName, name)
    assert.equal(render(Icon), render(cjs[name]))
  }
})

test("SVG attributes, title, labels and decorative defaults", () => {
  const svg = render(icons.Home)
  assert.match(svg, /width="24" height="24" viewBox="0 0 24 24"/)
  assert.match(svg, /stroke="currentColor"/)
  assert.match(svg, /aria-hidden="true"/)
  assert.doesNotMatch(svg, /\bid=|role=|<title/)
  const named = render(icons.Home, {
    title: "Home & office", className: "nav", size: "1em", color: "#fc5028",
    variant: "bold", "data-state": "active"
  })
  assert.match(named, /<title>Home &amp; office<\/title>/)
  assert.match(named, /width="1em" height="1em"/)
  assert.match(named, /role="img"/)
  assert.match(named, /class="nav"/)
  assert.match(named, /data-state="active"/)
  assert.match(named, /fill="#fc5028"/)
  assert.doesNotMatch(named, /aria-hidden=|variant=| weight=| size=/)
  for (const key of ["aria-label", "aria-labelledby"]) {
    assert.doesNotMatch(render(icons.Search, { [key]: "Search" }), /aria-hidden=/)
  }
  assert.match(render(icons.Bell, { title: "Bell", "aria-hidden": true }), /aria-hidden="true"/)
})

test("weight is quantized, sets uniform strokes and respects fixed Bold", () => {
  const bank = render(icons.Bank)
  assert.equal(bank, render(icons.Bank, {weight: 1.5}))
  assert.deepEqual([...bank.matchAll(/stroke-width="([^"]+)"/g)].map(m => m[1]), Array(5).fill("1.5"))
  assert.match(render(icons.ArrowRight, {weight: 1.85}), /stroke-width="1.85"/)
  assert.equal(render(icons.Home, {variant:"bold"}), render(icons.Home, {variant:"bold", weight:2}))
  assert.equal(render(icons.ArrowRight, {weight:0}), render(icons.ArrowRight, {weight:1.4}))
  assert.equal(render(icons.Home, {weight:3}), render(icons.Home, {weight:2}))
  assert.equal(render(icons.Home, {weight:1.83}), render(icons.Home, {weight:1.85}))
  assert.equal(render(icons.Home, {weight:NaN}), render(icons.Home))
  assert.notEqual(render(icons.GridDots, {weight:2}), render(icons.GridDots, {weight:1.4}))
  assert.equal(render(icons.GridDots, {weight:2}), render(icons.GridDots, {weight:2, variant:"bold"}))
})
