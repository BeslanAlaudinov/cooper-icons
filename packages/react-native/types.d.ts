import type { ForwardRefExoticComponent, RefAttributes } from "react"
import type { Svg, SvgProps } from "react-native-svg"

export interface CooperIconProps extends Omit<SvgProps, "children" | "ref"> {
  /** Width and height in layout units. Defaults to 24. */
  size?: number
  variant?: "outline" | "bold"
  /** 1.40–2.00 in 0.05 steps. Independent Bold artwork has a fixed weight. */
  weight?: number
  /** Accessible name unless accessibilityLabel is supplied. */
  title?: string
}

export type CooperIcon = ForwardRefExoticComponent<CooperIconProps & RefAttributes<Svg>>
