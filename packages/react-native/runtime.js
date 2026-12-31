"use strict"
const { createElement, forwardRef } = require("react")
const { Svg, Path, Circle } = require("react-native-svg")

module.exports = function createIcon(name, outline, bold, radii) {
  const Icon = forwardRef(function CooperIcon({
    size = 24, color = "#18181B", variant = "outline", weight = 1.7,
    title, accessibilityLabel = title, ...props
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
        attrs.strokeWidth = (Math.round(source.strokeWidth * 1000) + (slot - 6) * 50) / 1000
      } else {
        attrs.fill = color
      }
      if (radii) attrs.r = radii[slot][i]
      return createElement(tag === "circle" ? Circle : Path, attrs)
    })
    const named = Boolean(accessibilityLabel || props["aria-label"] || props["aria-labelledby"])
    return createElement(Svg, {
      width: size, height: size, viewBox: "0 0 24 24",
      accessible: named, accessibilityLabel,
      accessibilityRole: named ? "image" : undefined,
      ...props, ref
    }, elements)
  })
  Icon.displayName = name
  return Icon
}
