# Cooper Icons for React

1,472 SVG icons for React 18 and 19. Each component renders an inline SVG with Outline and Bold variants. No icon font, stylesheet or network request is required.

## Install the local preview

From the directory containing the preview archive, run:

```sh
npm install ./cooper-icons-react-0.1.0.tgz
```

## Usage

```tsx
import { Bookmark, Home } from "@cooper-icons/react"

export function Navigation({ saved, onToggle }: { saved: boolean; onToggle: () => void }) {
  return (
    <nav>
      <a href="/"><Home size={20} /> Home</a>
      <button type="button" aria-label="Save" aria-pressed={saved} onClick={onToggle}>
        <Bookmark size={20} variant={saved ? "bold" : "outline"} />
      </button>
    </nav>
  )
}
```

Use named ES imports so a production bundler can drop unused icons. An icon ID such as `arrow-right` becomes `ArrowRight`. The package also supports CommonJS and exports the TypeScript types `CooperIcon` and `CooperIconProps`.

## Props

| Prop | Default | Description |
| --- | --- | --- |
| `size` | `24` | Width and height as a number or CSS length, e.g. `"1em"`. |
| `color` | `"currentColor"` | Inherits the surrounding text color by default. |
| `variant` | `"outline"` | `"outline"` or `"bold"`. |
| `weight` | `1.7` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. |
| `title` | — | Accessible title for a standalone icon. |

Weight adjusts individual line widths relative to the original drawing. Some icons use one drawing for both variants. These stay adjustable in Bold. Other Bold drawings have a fixed weight.

SVG attributes such as `className`, `style`, `aria-label` and `data-*` pass through. The ref points to the SVG element. Explicit `width` or `height` overrides the corresponding dimension.

Icons are decorative by default. For an icon-only button, label the button. For a meaningful standalone image, give the icon a title or ARIA name.

```tsx
import { ArrowRight, Bell } from "@cooper-icons/react"

export const next = <ArrowRight size="1em" weight={1.85} />
export const notifications = <Bell title="Notifications" color="#fc5028" variant="bold" />
```

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
