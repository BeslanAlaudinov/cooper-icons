<p align="center">
  <img src="docs/cooper.svg" width="210" alt="Cooper">
</p>

# Cooper Icons

1,472 editable icons in 47 categories. Every icon has a **Bold** and an **Outline** SVG on a 24 × 24 grid.

<!-- <a href="{{COOPER_WEBSITE_URL}}">Website</a> -->

[Browse Bold](icons/bold) / [Browse Outline](icons/outline) / [Find an icon](packages/core/catalog.json) / [Usage guide](docs/usage.md)

| Style | Home | Search | Calendar | Bell | Folder | Bookmark | Settings |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Outline** | ![Home](icons/outline/home.svg) | ![Search](icons/outline/search.svg) | ![Calendar](icons/outline/calendar.svg) | ![Bell](icons/outline/bell.svg) | ![Folder](icons/outline/folder.svg) | ![Bookmark](icons/outline/bookmark.svg) | ![Settings](icons/outline/settings.svg) |
| **Bold** | ![Home](icons/bold/home.svg) | ![Search](icons/bold/search.svg) | ![Calendar](icons/bold/calendar.svg) | ![Bell](icons/bold/bell.svg) | ![Folder](icons/bold/folder.svg) | ![Bookmark](icons/bold/bookmark.svg) | ![Settings](icons/bold/settings.svg) |

## Matching the catalog

Version 0.2.0 uses a uniform stroke of 1.5 units on a 24 × 24 grid. At 16 px that becomes 1 px, and at 32 px it becomes 2 px. The 0.1.0 packages used different line widths. Upgrade the package and compare any custom weights when updating a project.

The catalog keeps display names separate from import names. For example, CCTV, CO₂ and X-ray use the IDs `cctv`, `co2` and `x-ray`. Their component exports remain `Cctv`, `Co2` and `XRay`.

## Use an icon

Copy the SVG you need into your project. For example, copy [Outline Home](icons/outline/home.svg) to `icons/home.svg`, then reference it in HTML.

```html
<a href="/">
  <img src="icons/home.svg" width="20" height="20" alt="">
  Home
</a>
```

For inline SVG that inherits the text color, run this command from the repository root with Python 3.10 or later.

```sh
python scripts/export.py home --style outline --size 20
```

The [usage guide](docs/usage.md) covers color, stroke weight, accessibility and metadata. No runtime library is required.

## Framework packages

Each package uses the same drawings as the SVG catalog. Select your framework for installation instructions and examples. To test unreleased changes, [build a local archive](CONTRIBUTING.md#build-and-test-the-framework-packages).

| Framework | Package | Example |
| --- | --- | --- |
| [React](packages/react/README.md) | [`@cooper-icons/react`](https://www.npmjs.com/package/@cooper-icons/react) | `<Home size={20} />` |
| [Vue](packages/vue/README.md) | [`@cooper-icons/vue`](https://www.npmjs.com/package/@cooper-icons/vue) | `<Home :size="20" />` |
| [Svelte](packages/svelte/README.md) | [`@cooper-icons/svelte`](https://www.npmjs.com/package/@cooper-icons/svelte) | `<Home size={20} />` |
| [React Native](packages/react-native/README.md) | [`@cooper-icons/react-native`](https://www.npmjs.com/package/@cooper-icons/react-native) | `<Home size={20} />` |
| [Flutter](packages/flutter/README.md) | `cooper_icons` | `CooperIcon(CooperIcons.home, size: 20)` |

## Help and contributions

[Report an issue](https://github.com/BeslanAlaudinov/cooper-icons/issues) with the icon name, style and a short description. See [Contributing](CONTRIBUTING.md) to check a change locally.

## Author and license

Created by Beslan Alaudinov ([@BeslanAlaudinov](https://github.com/BeslanAlaudinov)).

Free to use and edit in permitted personal, commercial and client projects. Attribution is optional. The [Cooper Icons License](LICENSE) lists restricted uses and rules for redistribution.
