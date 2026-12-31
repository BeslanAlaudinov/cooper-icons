import assert from "node:assert/strict"
import { once } from "node:events"
import { readFileSync } from "node:fs"
import { registerHooks } from "node:module"
import { fileURLToPath } from "node:url"
import { compile } from "svelte/compiler"
import { render } from "svelte/server"

// Compile the source components with the installed Svelte version for SSR.
registerHooks({
  load(url, context, next) {
    if (!url.endsWith(".svelte")) return next(url, context)
    const filename = fileURLToPath(url)
    const result = compile(readFileSync(filename, "utf8"), { filename, generate: "server" })
    return { format: "module", source: result.js.code, shortCircuit: true }
  }
})

const icons = await import("@cooper-icons/svelte")
const svg = (Icon, props = {}) => render(Icon, { props }).body.replace(/<!--.*?-->/gs, "").replace(/[\r\n]/g, " ").trim()

const { default: Home } = await import("@cooper-icons/svelte/icons/home")
assert.equal(Home, icons.Home)
const home = svg(icons.Home)
assert.match(home, /width="24" height="24"/)
assert.equal(home, svg(icons.Home, {weight: 1.5}))
assert.deepEqual([...svg(icons.Bank).matchAll(/stroke-width="([^"]+)"/g)].map(m => m[1]), Array(5).fill("1.5"))
assert.match(home, /stroke="currentColor"/)
assert.match(home, /aria-hidden="true"/)
assert.doesNotMatch(home, /role=|<title| id=/)
const named = svg(icons.Home, { title: "Home & office", size: "1em", class: "nav" })
assert.match(named, /<title>Home &amp; office<\/title>/)
assert.match(named, /width="1em" height="1em"/)
assert.match(named, /role="img"/)
assert.match(named, /class="nav"/)
assert.doesNotMatch(named, /aria-hidden=/)
assert.doesNotMatch(svg(icons.Search, { "aria-label": "Find" }), /aria-hidden=/)
assert.equal(svg(icons.Home, {weight: 1.83}), svg(icons.Home, {weight: 1.85}))
assert.equal(svg(icons.Home, {weight: 3}), svg(icons.Home, {weight: 2}))
assert.equal(svg(icons.Home, {weight: NaN}), home)

for (const [name, Icon] of Object.entries(icons)) {
  for (const variant of ["outline", "bold"]) {
    for (let step = 140; step <= 200; step += 5) {
      const result = svg(Icon, { variant, weight: step / 100, size: 20, color: "#fc5028" })
      if (!process.stdout.write(name + " " + result + "\n")) await once(process.stdout, "drain")
    }
  }
}
