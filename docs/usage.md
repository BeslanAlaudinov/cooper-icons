# Using Cooper Icons

## Choose a drawing

Use the same file name in [Outline](../icons/outline) and [Bold](../icons/bold) to switch styles. For example, compare [Bookmark Outline](../icons/outline/bookmark.svg) and [Bookmark Bold](../icons/bold/bookmark.svg). Some symbols, such as [Arrow Right](../icons/outline/arrow-right.svg), use one drawing in both styles.

Each source SVG is 24 × 24 with named layers and a default color of `#18181B`. Keep the viewBox when resizing.

## Export inline SVG

Run the [export script](../scripts/export.py) from the repository root with Python 3.10 or later. It writes one SVG to standard output and leaves the original intact.

```sh
python scripts/export.py arrow-right --size 20 --weight 1.85
python scripts/export.py bookmark --style bold --color "#FC5028" --size 32
```

| Option | Default | Accepted values |
| --- | --- | --- |
| `--style` | `outline` | `outline` or `bold` |
| `--size` | `24` | A positive integer in pixels |
| `--color` | `currentColor` | `currentColor` or a six-digit hex color |
| `--weight` | `1.70` | `1.40` to `2.00` in steps of `0.05` |

### Color and layer IDs

Paste the exported SVG directly into HTML to inherit the parent text color. An image loaded with `<img>` cannot inherit that color. Use an explicit hex color for a standalone image.

The export script removes editor layer IDs so repeated icons can share a page without duplicate IDs.

### Stroke weight

Weight shifts the original widths by the difference from 1.70. For example, changing the setting to 1.85 adds 0.15 units to each adjustable stroke. This preserves the differences between fine details and heavier outlines.

Outline drawings and shared drawings support adjustable weight. Distinct Bold drawings have a fixed weight. Dot patterns use individual circle sizes for each setting.

## Accessibility

- If the surrounding text already describes the action, use `alt=""` on an image or `aria-hidden="true"` on inline SVG.
- Give an icon-only button an accessible name that describes its action.

```html
<button type="button" aria-label="Save to bookmarks">
  <img src="icons/outline/bookmark.svg" width="24" height="24" alt="">
</button>
```

## Search the catalog

The [catalog](../packages/core/catalog.json) maps each icon ID to its primary category, English keywords and a `shared` flag. Optional fields list other categories, the base icon for a variant and per-weight circle radii. See the [TypeScript definitions](../packages/core/types.d.ts).

This example runs in Python from the repository root.

```python
import json
from pathlib import Path

catalog = json.loads(Path("packages/core/catalog.json").read_bytes())
query = "house"
for name, icon in catalog.items():
    if query in name or query in icon["keywords"]:
        print(f"icons/outline/{name}.svg")
```
