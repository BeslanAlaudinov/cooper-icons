// The generated module imports h from Vue.
function createIcon(name, outline, bold, radii) {
  function Icon({
    size = 24, color = "currentColor", variant = "outline", weight = 1.7, title
  }, { attrs }) {
    const fixed = variant === "bold" && bold !== null
    // Static Vue template attributes arrive as strings.
    const value = typeof weight === "string" && weight.trim() ? Number(weight) : weight
    const slot = fixed || !Number.isFinite(value)
      ? 6
      : Math.max(0, Math.min(12, Math.round(value * 20) - 28))
    const elements = (fixed ? bold : outline).map(([tag, source], i) => {
      const layer = { ...source }
      if (layer.stroke) {
        layer.stroke = color
        layer["stroke-width"] = (Math.round(source["stroke-width"] * 1000) + (slot - 6) * 50) / 1000
      } else {
        layer.fill = color
      }
      if (radii) layer.r = radii[slot][i]
      return h(tag, layer)
    })
    if (title) elements.unshift(h("title", title))
    const named = Boolean(title || attrs["aria-label"] || attrs["aria-labelledby"])
    return h("svg", {
      xmlns: "http://www.w3.org/2000/svg",
      width: size, height: size, viewBox: "0 0 24 24",
      focusable: "false",
      role: named ? "img" : undefined,
      "aria-hidden": named ? undefined : "true",
      ...attrs
    }, elements)
  }
  Icon.displayName = name
  Icon.props = ["size", "color", "variant", "weight", "title"]
  Icon.inheritAttrs = false
  return Icon
}
