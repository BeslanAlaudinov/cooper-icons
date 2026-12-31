import assert from "node:assert/strict"
import { createRequire } from "node:module"
import test from "node:test"
import { h } from "vue"
import { renderToString } from "vue/server-renderer"
import * as icons from "@cooper-icons/vue"

const render = (Icon, props) => renderToString(h(Icon, props))

test("ES modules and CommonJS provide the same icons", async () => {
  const cjs = createRequire(import.meta.url)("@cooper-icons/vue")
  assert.deepEqual(Object.keys(cjs).sort(), Object.keys(icons).sort())
  for (const [name, Icon] of Object.entries(icons)) {
    assert.equal(Icon.displayName, name)
    assert.equal(await render(Icon), await render(cjs[name]))
  }
})

test("SVG attributes, title, labels and decorative defaults", async () => {
  const svg = await render(icons.Home)
  assert.match(svg, /width="24" height="24" viewBox="0 0 24 24"/)
  assert.match(svg, /stroke="currentColor"/)
  assert.match(svg, /aria-hidden="true"/)
  assert.doesNotMatch(svg, /\bid=|role=|<title/)
  const named = await render(icons.Home, {
    title: "Home & office", class: "nav", size: "1em", color: "#fc5028",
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
    assert.doesNotMatch(await render(icons.Search, { [key]: "Search" }), /aria-hidden=/)
  }
  assert.match(await render(icons.Bell, { title: "Bell", "aria-hidden": true }), /aria-hidden="true"/)
})

test("weight sets uniform strokes, adjusts dots and respects fixed Bold", async () => {
  const bank = await render(icons.Bank)
  assert.equal(bank, await render(icons.Bank, {weight: 1.5}))
  assert.deepEqual([...bank.matchAll(/stroke-width="([^"]+)"/g)].map(m => m[1]), Array(5).fill("1.5"))
  assert.match(await render(icons.ArrowRight, {weight: "1.85"}), /stroke-width="1.85"/)
  assert.equal(await render(icons.Home, {variant:"bold"}), await render(icons.Home, {variant:"bold", weight:2}))
  assert.equal(await render(icons.ArrowRight, {weight:0}), await render(icons.ArrowRight, {weight:1.4}))
  assert.equal(await render(icons.Home, {weight:3}), await render(icons.Home, {weight:2}))
  assert.equal(await render(icons.Home, {weight:1.83}), await render(icons.Home, {weight:1.85}))
  assert.equal(await render(icons.Home, {weight:NaN}), await render(icons.Home))
  assert.notEqual(await render(icons.GridDots, {weight:2}), await render(icons.GridDots, {weight:1.4}))
  assert.equal(await render(icons.GridDots, {weight:2}), await render(icons.GridDots, {weight:2, variant:"bold"}))
})
