# Contributing to Cooper Icons

## Report an issue

Include the icon ID, style, display size and weight. Describe the expected result and attach a cropped screenshot if it helps. Remove private information from screenshots.

## Propose a change

1. Keep the 24 × 24 viewBox and preserve existing icon IDs. Use lowercase names with hyphens for new icons.
2. Provide both SVGs under `icons/outline` and `icons/bold`. Use original artwork with named path or circle layers. Set every adjustable stroke to 1.5 on the 24-unit grid. Check the result at 16, 20 and 40 px.
3. Update [the catalog](packages/core/catalog.json) in alphabetical order. Include the display `name` and English search terms. Set `shared` to true only when the two drawings match.
4. Run the checks from the repository root with Python 3.10 or later.

```sh
python -B scripts/check.py
```

Maintainers import accepted changes into the editable master catalog and regenerate the public files before release. Changes made only to the generated SVGs will be lost on the next export.

The checks cover icon pairs, duplicate drawings, SVG structure, metadata and adjustable weights. Include before-and-after images for visual changes.

## Build and test the framework packages

Each generator reads the same SVG pairs and weight tables using Python 3.10 or later. Make artwork changes in the source files, then rebuild and retest each package. Tests compare all icons in both styles at every supported weight with the SVG exporter.

### React, Vue, Svelte and React Native

Use Node.js 24 LTS and npm. Commit dependency lockfiles when updating dependencies. Start in the repository root and replace `react` with `vue`, `svelte` or `react-native` as needed.

```sh
cd packages/react
npm ci --ignore-scripts
npm test
npm pack
```

Install the resulting archive in a separate app with the matching framework. For example, run `npm install /path/to/cooper-icons-react-0.2.0.tgz` in a React app. Follow the usage examples in the package README. For React Native, install the required version of `react-native-svg` and use direct icon imports to keep the bundle small.

### Flutter

Add Flutter 3.50.4 to PATH to reproduce the locked test environment. From the repository root:

```sh
cd packages/flutter
python -B build.py
flutter pub get --enforce-lockfile
flutter analyze
flutter test
python -B verify.py
python -B build.py --pack
```

Extract the archive into a separate app and follow the [Flutter guide](packages/flutter/README.md). The archive bundles Dart sources, the license, the package manifest and the README.
