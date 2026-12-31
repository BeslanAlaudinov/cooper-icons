/** Enable resolveJsonModule in TypeScript to infer names from the catalog. */
export type IconId = keyof typeof import("./catalog.json")
export type IconStyle = "outline" | "bold"
export type IconPath = `icons/${IconStyle}/${IconId}.svg`

export interface IconMetadata {
  /** Display label. Use the catalog key for paths and imports. */
  name: string
  category: string
  keywords: readonly string[]
  /** Both styles use the same adjustable drawing. */
  shared: boolean
  alsoIn?: readonly string[]
  variantOf?: IconId
  /** Ordered by SVG layer, keyed by two-decimal weight (for example "1.50"). */
  radii?: Readonly<Record<string, readonly number[]>>
}

export type Catalog = Readonly<Record<IconId, IconMetadata>>
