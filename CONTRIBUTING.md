# Contributing to Cooper Icons

## Report an issue

Include the icon ID, style, display size and weight. Describe the expected result and attach a cropped screenshot if it helps. Remove private information from screenshots.

## Propose a change

1. Keep the 24 × 24 viewBox and preserve existing icon IDs. Use lowercase names with hyphens for new icons.
2. Provide both SVGs under `icons/outline` and `icons/bold`. Use original artwork with named path or circle layers. Check the result at 16, 20 and 40 px.
3. Update [the catalog](packages/core/catalog.json) in alphabetical order. Add English search terms. Set `shared` to true only when the two drawings match.
4. Run the checks from the repository root with Python 3.10 or later.

```sh
python -B scripts/check.py
```

The checks cover icon pairs, duplicate drawings, SVG structure, metadata and adjustable weights. Include before-and-after images for visual changes.
