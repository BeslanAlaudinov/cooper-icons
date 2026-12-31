// The root project's npm override must also work with the optional CSS entry point.
const { parse } = require("react-native-svg")
const { inlineStyles } = require("react-native-svg/css")

test("the SVG peer can still apply a stylesheet with the pinned selector engine", () => {
  const svg = '<svg><style>.accent { fill: #fc5028; }</style><circle class="accent" cx="12" cy="12" r="6"/></svg>'
  const doc = parse(svg, inlineStyles)
  const circle = doc.children.find(child => child.props?.r === "6" || child.props?.r === 6)
  expect(circle.props.style.fill).toBe("#fc5028")
})
