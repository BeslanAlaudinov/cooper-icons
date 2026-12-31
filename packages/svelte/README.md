# Cooper Icons for Svelte

1,472 Svelte 5 components for inline SVG icons in Outline and Bold. Import the components you use. Each icon includes its own geometry. No network request, icon font or external stylesheet is needed.

## Install the local preview

From your Svelte app, install the preview archive by path.

```sh
npm install ./cooper-icons-svelte-0.1.0.tgz
```

Use a bundler that compiles Svelte components, such as SvelteKit or Vite with the Svelte plugin.

## Usage

```svelte
<script lang="ts">
  import { Bookmark, Home } from '@cooper-icons/svelte'

  let saved = $state(false)
</script>

<a href="/"><Home size={20} /> Home</a>
<button
  type="button"
  aria-label="Save"
  aria-pressed={saved}
  onclick={() => saved = !saved}
>
  <Bookmark size={20} variant={saved ? 'bold' : 'outline'} />
</button>
```

An ID like `arrow-right` becomes `ArrowRight`. Use named imports to let production bundlers remove unused components. The package exports the types `CooperIcon` and `CooperIconProps`.

For a faster build, import a single component by its catalog ID. This lets the Svelte compiler skip the rest of the library.

~~~svelte
<script>
  import ArrowRight from '@cooper-icons/svelte/icons/arrow-right'
</script>

<ArrowRight size={20} />
~~~

## Props

| Prop | Default | Description |
| --- | --- | --- |
| `size` | `24` | Width and height as a number or CSS length, e.g. `"1em"`. |
| `color` | `"currentColor"` | Inherits the surrounding text color by default. |
| `variant` | `"outline"` | `"outline"` or `"bold"`. |
| `weight` | `1.7` | Rounded to the nearest 0.05 and clamped to 1.40–2.00. |
| `title` | — | Accessible title for a standalone icon. |

Weight adjusts individual lines relative to the original drawing. Icons with a single drawing stay adjustable in both variants. Distinct Bold drawings have fixed weight.

SVG attributes such as `class`, `style`, `aria-label`, `data-*` and event handlers pass through. Explicit `width` or `height` overrides the corresponding dimension.

Icons are decorative by default. Label icon-only buttons on the button itself. Give meaningful standalone icons a title or ARIA name.

```svelte
<script>
  import { ArrowRight, Bell } from '@cooper-icons/svelte'
</script>

<ArrowRight size="1em" weight={1.85} />
<Bell title="Notifications" color="#fc5028" variant="bold" />
```

## License

Copyright Beslan Alaudinov (@BeslanAlaudinov). Free for permitted personal and commercial projects under the included Cooper Icons License. See LICENSE for usage and redistribution restrictions.
