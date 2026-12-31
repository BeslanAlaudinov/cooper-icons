# Cooper Icons for Flutter

[GitHub](https://github.com/BeslanAlaudinov/cooper-icons) / [Usage guide](https://github.com/BeslanAlaudinov/cooper-icons/blob/main/docs/usage.md) / [Report an issue](https://github.com/BeslanAlaudinov/cooper-icons/issues)

1,472 icons with Outline and Bold variants, adjustable weights and support for Flutter's IconTheme.

## Install the local preview

In the repository root, run `python -B packages/flutter/build.py --pack`. In `packages/flutter`, extract `cooper_icons-0.2.0.tar.gz` into `vendor/cooper_icons` in your app. Add the package to your existing `dependencies` in `pubspec.yaml`.

```yaml
dependencies:
  cooper_icons:
    path: vendor/cooper_icons
```

Run `flutter pub get`. The package uses flutter_svg internally. The artwork is compiled with your app and requires no asset registration, font or network request.

## Usage

```dart
import 'package:cooper_icons/cooper_icons.dart';
import 'package:flutter/material.dart';

Widget bookmarkButton(bool saved, VoidCallback onPressed) {
  return IconButton(
    tooltip: saved ? 'Remove bookmark' : 'Save bookmark',
    onPressed: onPressed,
    icon: CooperIcon(
      CooperIcons.bookmark,
      variant: saved ? CooperVariant.bold : CooperVariant.outline,
      size: 20,
      weight: 1.85,
    ),
  );
}
```

Use lower camel case for IDs. For example, `arrow-right` becomes `CooperIcons.arrowRight`. The constants let the compiler remove unused drawings from release builds.

| Parameter | Default | Description |
| --- | --- | --- |
| `size` | IconTheme | Width and height in logical pixels. |
| `color` | IconTheme | Flutter Color for the drawing. |
| `variant` | `CooperVariant.outline` | Select `CooperVariant.bold` for Bold. |
| `weight` | `1.5` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. |
| `semanticLabel` | null | Accessible name for a standalone icon. |

Outline strokes use the selected width on a 24 × 24 grid. Dot patterns adjust their radii. Bold icons have a fixed weight unless the two variants share one drawing. Decorative icons are excluded from semantics by default. Label the surrounding button if it provides the action.

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
