import type { FunctionalComponent, SVGAttributes } from "vue"

export interface CooperIconProps extends Omit<SVGAttributes, "size" | "color" | "title" | "variant" | "weight" | "innerHTML" | "textContent"> {
  /** Width and height in CSS pixels or CSS units. Defaults to 24. */
  size?: number | string
  /** Defaults to currentColor. */
  color?: string
  variant?: "outline" | "bold"
  /** 1.40–2.00 in 0.05 steps. Independent Bold artwork has a fixed weight. */
  weight?: number | `${number}`
  /** Adds an SVG title. Icons without a title or ARIA name are decorative. */
  title?: string
}

export type CooperIcon = FunctionalComponent<CooperIconProps>
