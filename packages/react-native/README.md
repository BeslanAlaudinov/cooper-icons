# Cooper Icons for React Native

[GitHub](https://github.com/BeslanAlaudinov/cooper-icons) / [Usage guide](https://github.com/BeslanAlaudinov/cooper-icons/blob/main/docs/usage.md) / [Report an issue](https://github.com/BeslanAlaudinov/cooper-icons/issues) / [npm](https://www.npmjs.com/package/@cooper-icons/react-native)

Typed SVG icons for React Native 0.80+ and React 19. The components use `react-native-svg` 15.16 or later in the 15.x series.

## Installation

In a React Native project, install both packages together.

```sh
npm install @cooper-icons/react-native react-native-svg@^15.16.0
```

In an Expo project, let Expo choose the native dependency. Check that the selected version satisfies the range above.

```sh
npx expo install react-native-svg
npm install @cooper-icons/react-native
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
| `weight` | `1.5` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. Outline lines use the selected width. Dot patterns adjust their radii. Distinct Bold drawings have a fixed weight. |
| `title` | — | Accessible name for a standalone icon. An explicit `accessibilityLabel` takes precedence. |

Unnamed icons are decorative by default. Label a button at the button level. Other SVG props, including `testID`, `accessible` and `style`, pass through to the root `Svg` element. The ref points to that element. Import the `CooperIcon` and `CooperIconProps` types from the package root.

## SVG input

Cooper uses bundled paths and circles. The components never load remote SVGs or parse stylesheets. Keep `react-native-svg` updated and review `npm audit --omit=dev` in your app. Treat SVG or CSS received from outside the application as untrusted input.

### Checking the optional CSS parser

With `react-native-svg@15.16.2`, npm can report advisories in the optional CSS selector path. If your app uses that exact peer version, first check for a compatible upstream fix. As a temporary measure, the following entry in the **application's root** `package.json` selects the version tested here with Node 24. Merge it with any existing overrides.

```json
{
  "overrides": {
    "react-native-svg@15.16.2": { "css-select": "7.0.0" }
  }
}
```

Run `npm install` and `npm audit --omit=dev`. Test your app's Metro build and any styled SVGs before shipping. This changes a major dependency. Our tests cover Cooper's native components and a basic styled SVG. npm ignores [overrides in installed dependencies](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/#overrides).

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
