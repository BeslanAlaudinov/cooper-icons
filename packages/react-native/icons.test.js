// Cooper only needs native SVG primitives. Fail if a rendering path loads CSS parsers.
jest.mock("css-select", () => { throw new Error("Unexpected CSS selector dependency") }, {virtual: true})
jest.mock("react-native-svg/css", () => { throw new Error("Unexpected SVG CSS entry point") }, {virtual: true})

const React = require("react")
const { act, create } = require("react-test-renderer")
const { Svg, Circle, Path } = require("react-native-svg")
const { execFileSync } = require("node:child_process")
const icons = require("./dist/index.js")

test("individual imports and the index use the same component", () => {
  expect(require("./icons/bookmark")).toBe(icons.Bookmark)
  expect(require("./icons/arrow-right")).toBe(icons.ArrowRight)
})

test("native SVG forwards refs, labels, styles, state and colors", async () => {
  const ref = React.createRef()
  let tree
  await act(() => {
    tree = create(React.createElement(icons.Bookmark, { ref, testID: "saved" }))
  })
  expect(ref.current).toBeInstanceOf(Svg)
  const svg = () => tree.root.findByType(Svg).props
  expect(svg()).toMatchObject({ width: 24, height: 24, accessible: false, testID: "saved" })
  expect(tree.root.findAllByType(Path)[0].props.stroke).toBe("#18181B")
  expect(tree.root.findAllByType(Path)[0].props.strokeWidth).toBe(1.5)
  await act(() => {
    tree.update(React.createElement(icons.Bookmark, {
      title: "Saved", color: "#fc5028", variant: "bold", size: 20,
    }))
  })
  expect(svg()).toMatchObject({
    accessible: true, accessibilityRole: "image", accessibilityLabel: "Saved", width: 20, height: 20,
  })
  expect(tree.root.findAllByType(Path)[0].props.fill).toBe("#fc5028")
  await act(() => {
    tree.update(React.createElement(icons.GridDots, { title: "Grid", accessibilityLabel: "Actions" }))
  })
  expect(svg().accessibilityLabel).toBe("Actions")
  expect(tree.root.findAllByType(Circle).length).toBeGreaterThan(0)
  await act(() => tree.unmount())
})

test("the native layers match every SVG export", () => {
  // Compare the actual Svg, Path and Circle props before native platform conversion.
  // Batch the reference checker to keep memory bounded for the full library.
  const names = execFileSync("python", ["-B", "verify.py", "--names"], {cwd: __dirname})
  expect(Object.keys(icons)).toEqual(JSON.parse(names))
  const entries = Object.entries(icons)
  for (let i = 0; i < entries.length; i += 64) {
    const rows = []
    for (const [name, Icon] of entries.slice(i, i + 64)) {
      for (const variant of ["outline", "bold"]) {
        for (let w = 140; w <= 200; w += 5) {
          const el = Icon.render({ variant, weight: w / 100, size: 20, color: "#fc5028" }, null)
          if (el.type !== Svg || el.props.width !== 20 || el.props.height !== 20 ||
              el.props.viewBox !== "0 0 24 24") throw new Error(name)
          const data = el.props.children.map(({type, props}) => [
            type === Circle ? "circle" : type === Path ? "path" : "unknown", props
          ])
          rows.push([name, variant, w, data])
        }
      }
    }
    execFileSync("python", ["-B", "verify.py"], {input: JSON.stringify(rows), cwd: __dirname})
  }
}, 120000)
