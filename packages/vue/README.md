# Cooper Icons for Vue

[GitHub](https://github.com/BeslanAlaudinov/cooper-icons) / [Usage guide](https://github.com/BeslanAlaudinov/cooper-icons/blob/main/docs/usage.md) / [Report an issue](https://github.com/BeslanAlaudinov/cooper-icons/issues) / [npm](https://www.npmjs.com/package/@cooper-icons/vue)

1,472 SVG icons for Vue 3.2.47 and later in the Vue 3 series. Each component renders an inline SVG with Outline and Bold variants. No icon font, stylesheet or network request is required.

## Installation

```sh
npm install @cooper-icons/vue
```

## Usage

```vue
<script setup lang="ts">
import { ref } from "vue"
import { Bookmark, Home } from "@cooper-icons/vue"

const saved = ref(false)
</script>

<template>
  <nav>
    <a href="/"><Home :size="20" /> Home</a>
    <button type="button" aria-label="Save" :aria-pressed="saved" @click="saved = !saved">
      <Bookmark :size="20" :variant="saved ? 'bold' : 'outline'" />
    </button>
  </nav>
</template>
```

Use named ES imports so a production bundler can drop unused icons. An icon ID such as `arrow-right` becomes `ArrowRight`. The package also supports CommonJS and exports the TypeScript types `CooperIcon` and `CooperIconProps`.

## Props

| Prop | Default | Description |
| --- | --- | --- |
| `size` | `24` | Width and height as a number or CSS length, e.g. `"1em"`. |
| `color` | `"currentColor"` | Inherits the surrounding text color by default. |
| `variant` | `"outline"` | `"outline"` or `"bold"`. |
| `weight` | `1.5` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. |
| `title` | — | Accessible title for a standalone icon. |

Outline strokes use the selected width on a 24 × 24 grid. Dot patterns adjust their radii. Some icons use one drawing for both variants. These stay adjustable in Bold. Other Bold drawings have a fixed weight.

SVG attributes such as `class`, `style`, `aria-label` and `data-*` pass through. Explicit `width` or `height` overrides the corresponding dimension.

Icons are decorative by default. For an icon-only button, label the button. For a meaningful standalone image, give the icon a title or ARIA name.

```vue
<script setup>
import { ArrowRight, Bell } from "@cooper-icons/vue"
</script>

<template>
  <ArrowRight size="1em" :weight="1.85" />
  <Bell title="Notifications" color="#fc5028" variant="bold" />
</template>
```

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
