<script>
  let {
    drawing, size = 24, color = 'currentColor', variant = 'outline',
    weight = 1.7, title, ...props
  } = $props()

  const fixed = $derived(variant === 'bold' && drawing.bold !== null)
  const layers = $derived(fixed ? drawing.bold : drawing.outline)
  const slot = $derived(fixed || !Number.isFinite(weight)
    ? 6
    : Math.max(0, Math.min(12, Math.round(weight * 20) - 28)))
  const named = $derived(Boolean(title || props['aria-label'] || props['aria-labelledby']))

  function attributes(source, i) {
    const attrs = { ...source }
    if (source.stroke) {
      attrs.stroke = color
      attrs['stroke-width'] = (Math.round(source['stroke-width'] * 1000) + (slot - 6) * 50) / 1000
    } else {
      attrs.fill = color
    }
    if (drawing.radii) attrs.r = drawing.radii[slot][i]
    return attrs
  }
</script>

<svg
  xmlns="http://www.w3.org/2000/svg"
  width={size}
  height={size}
  viewBox="0 0 24 24"
  focusable="false"
  role={named ? 'img' : undefined}
  aria-hidden={named ? undefined : true}
  {...props}
>
  {#if title}<title>{title}</title>{/if}
  {#each layers as [tag, source], i}
    <svelte:element this={tag} {...attributes(source, i)}></svelte:element>
  {/each}
</svg>
