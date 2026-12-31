// The build supplies createElement and forwardRef for each module format.
function createIcon(name, outline, bold, radii) {
  const Icon = forwardRef(function CooperIcon({
    size = 24, color = "currentColor", variant = "outline", weight = 1.7,
    title, ...props
  }, ref) {
    const fixed = variant === "bold" && bold !== null
    const slot = fixed || !Number.isFinite(weight)
      ? 6
      : Math.max(0, Math.min(12, Math.round(weight * 20) - 28))
    const layers = fixed ? bold : outline
    const elements = layers.map(([tag, source], i) => {
      const attrs = { ...source, key: i }
      if (attrs.stroke) {
        attrs.stroke = color
        // Preserve the artwork's individual line widths to a thousandth of a unit.
        attrs.strokeWidth = (Math.round(source.strokeWidth * 1000) + (slot - 6) * 50) / 1000
      } else {
        attrs.fill = color
      }
      if (radii) attrs.r = radii[slot][i]
      return createElement(tag, attrs)
    })
    const named = Boolean(title || props["aria-label"] || props["aria-labelledby"])
    return createElement("svg", {
      xmlns: "http://www.w3.org/2000/svg",
      width: size, height: size, viewBox: "0 0 24 24",
      focusable: "false",
      role: named ? "img" : undefined,
      "aria-hidden": named ? undefined : true,
      ...props, ref
    }, title ? createElement("title", null, title) : null, elements)
  })
  Icon.displayName = name
  return Icon
}
