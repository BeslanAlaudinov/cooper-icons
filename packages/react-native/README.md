# Cooper Icons for React Native

Typed SVG icons for React Native 0.80+ and React 19. The components use `react-native-svg` 15.16 or later in the 15.x series.

## Local installation

Install the native dependency in your app before installing the preview archive. In an Expo project, use `npx expo install react-native-svg` and check that your SDK supports the version range above. For a bare React Native project:

```sh
npm install react-native-svg@^15.16.0
```

Install the archive from its local path:

```sh
npm install ./cooper-icons-react-native-0.1.0.tgz
```

If you added native code, run your project's iOS pod installation step where applicable and rebuild the app.

## Usage

Use a direct default import for a small Metro bundle. The path uses the icon ID in the catalog.

```tsx
import { Pressable } from "react-native"
import Bookmark from "@cooper-icons/react-native/icons/bookmark"

type Props = { saved: boolean; onToggle: () => void }

export function SaveButton({ saved, onToggle }: Props) {
  return (
    <Pressable
      accessibilityLabel="Save"
      accessibilityRole="button"
      accessibilityState={{ selected: saved }}
      onPress={onToggle}
    >
      <Bookmark size={20} color="#18181B" variant={saved ? "bold" : "outline"} />
    </Pressable>
  )
}
```

Named imports are available through the package root, e.g. `import { ArrowRight } from "@cooper-icons/react-native"`. Metro can include the entire catalog with that form. Prefer `import ArrowRight from "@cooper-icons/react-native/icons/arrow-right"` in production.

## Props

| Prop | Default | Description |
| --- | --- | --- |
| `size` | `24` | Width and height in layout units. Explicit width or height overrides that dimension. |
| `color` | `"#18181B"` | React Native color applied to strokes and fills. Pass your theme color explicitly. |
| `variant` | `"outline"` | `"outline"` or `"bold"`. |
| `weight` | `1.7` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. Separate Bold artwork has a fixed weight. |
| `title` | — | Accessible name for a standalone icon. An explicit `accessibilityLabel` takes precedence. |

Unnamed icons are decorative by default. Label a button at the button level. Other SVG props, including `testID`, `accessible` and `style`, pass through to the root `Svg` element. The ref points to that element. Import the `CooperIcon` and `CooperIconProps` types from the package root.

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
