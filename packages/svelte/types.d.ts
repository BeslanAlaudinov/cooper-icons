import type { Component } from "svelte"
import type { SVGAttributes } from "svelte/elements"

export interface CooperIconProps extends Omit<SVGAttributes<SVGSVGElement>, "children"> {
  /** Width and height in CSS pixels or CSS units. Defaults to 24. */
  size?: number | string
  /** Inherits currentColor by default. */
  color?: string
  variant?: "outline" | "bold"
  /** 1.40–2.00 in steps of 0.05. Distinct Bold drawings have fixed weight. */
  weight?: number
  /** Accessible name for a standalone icon. */
  title?: string
}

export type CooperIcon = Component<CooperIconProps>
