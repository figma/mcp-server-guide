# Batch Operations Pattern

> Part of the [figma-use-figjam skill](../SKILL.md). Patterns for modifying many existing nodes at once.

**Typical workflow:**

1. Find nodes using traversal APIs (`findAll`, `findAllWithCriteria`)
2. Apply modifications using the patterns below

## Performance Tips

### 1. Use findAllWithCriteria for Type-Based Searches

`findAllWithCriteria` is significantly faster than `findAll` when filtering by node type only.

```javascript
// ✅ FAST - Use findAllWithCriteria for type filtering
const textNodes = figma.currentPage.findAllWithCriteria({ types: ['TEXT'] })
const shapes = figma.currentPage.findAllWithCriteria({
  types: ['RECTANGLE', 'ELLIPSE', 'POLYGON', 'STAR'],
})

// ❌ SLOWER - findAll with type check
const textNodesSlow = figma.currentPage.findAll((n) => n.type === 'TEXT')

return { textCount: textNodes.length, shapeCount: shapes.length, slowSearchCount: textNodesSlow.length }
```

### 2. Limit Search Scope

Search within a specific node rather than the entire page.

```javascript
// ✅ FAST - Search within specific frame, using indexed type lookup
const frame = await figma.getNodeByIdAsync('123:456')
if (!frame || !('findAllWithCriteria' in frame)) {
  throw new Error('Expected a searchable container at 123:456')
}
const textInFrame = frame.findAllWithCriteria({ types: ['TEXT'] })

// ❌ SLOWER - Whole-page predicate scan
const allText = figma.currentPage.findAll((n) => n.type === 'TEXT')

return { scopedTextCount: textInFrame.length, pageTextCount: allText.length }
```

## Batch Modify Pattern

### Basic Batch Modification

```javascript
const page = figma.currentPage

// Find all buttons
const buttons = page.findAll((n) => n.name.toLowerCase().includes('button'))

// Modify each one
const mutatedNodeIds = []
for (const btn of buttons) {
  if ('fills' in btn) {
    btn.fills = [{ type: 'SOLID', color: { r: 0, g: 0.5, b: 1 } }]
    mutatedNodeIds.push(btn.id)
  }
}

return { mutatedNodeIds, matchedCount: buttons.length }
```

### With a Completion Summary

Return the affected IDs and completed count. Console output is not returned by `use_figma`.

```javascript
const nodes = figma.currentPage.findAllWithCriteria({ types: ['TEXT'] })

for (const node of nodes) {
  // Load all fonts (handles mixed fonts via styled segments)
  const segments = node.getStyledTextSegments(['fontName'])
  await Promise.all(segments.map((s) => figma.loadFontAsync(s.fontName)))
  node.fontSize = 16
}

return { mutatedNodeIds: nodes.map((node) => node.id), processedCount: nodes.length }
```

## Chunked Processing

For very large operations, process in chunks to avoid timeouts.

```javascript
async function processInChunks(nodes, chunkSize, processFn) {
  const results = []

  for (let i = 0; i < nodes.length; i += chunkSize) {
    const chunk = nodes.slice(i, i + chunkSize)

    for (const node of chunk) {
      const result = await processFn(node)
      results.push(result)
    }
  }
  return results
}

// Usage
const allText = figma.currentPage.findAllWithCriteria({ types: ['TEXT'] })

const mutatedNodeIds = await processInChunks(allText, 100, async (node) => {
  // Load all fonts (handles mixed fonts via styled segments)
  const segments = node.getStyledTextSegments(['fontName'])
  await Promise.all(segments.map((s) => figma.loadFontAsync(s.fontName)))
  node.textCase = 'UPPER'
  return node.id
})

return { mutatedNodeIds }
```

## Collecting Results

### Build Summary Object

```javascript
const textNodes = figma.currentPage.findAllWithCriteria({ types: ['TEXT'] })

// Collect statistics
const fontUsage = {}
for (const node of textNodes) {
  if (node.fontName && node.fontName.family) {
    const key = `${node.fontName.family} ${node.fontName.style}`
    fontUsage[key] = (fontUsage[key] || 0) + 1
  }
}

return { fontUsage }
```

### Group by Property

```javascript
const nodes = figma.currentPage.findAll((n) => 'fills' in n)

// Group by fill color
const byColor = {}
for (const node of nodes) {
  if (Array.isArray(node.fills) && node.fills.length > 0) {
    const fill = node.fills[0]
    if (fill.type === 'SOLID') {
      const key = `rgb(${Math.round(fill.color.r * 255)}, ${Math.round(fill.color.g * 255)}, ${Math.round(fill.color.b * 255)})`
      if (!byColor[key]) byColor[key] = []
      byColor[key].push(node.name)
    }
  }
}

return { byColor }
```

## Safe Batch Updates

### Check Before Modify

Return all affected IDs and a small sample of fill summaries. Text nodes can have mixed fills, which are represented by a symbol and need an explicit string in the result.

```javascript
const nodes = figma.currentPage.findAll((n) => n.name.includes('Button'))

const summarizeFills = (fills) =>
  fills === figma.mixed ? 'mixed' : { count: fills.length, firstType: fills[0]?.type ?? null }
const mutatedNodeIds = []
const skippedNodeIds = []
const sample = []
for (const node of nodes) {
  // Check if modification is possible
  if (!('fills' in node)) {
    skippedNodeIds.push(node.id)

    continue
  }

  const before = sample.length < 10 ? summarizeFills(node.fills) : null
  node.fills = [{ type: 'SOLID', color: { r: 0, g: 0.5, b: 1 } }]
  mutatedNodeIds.push(node.id)
  if (before !== null) {
    sample.push({ id: node.id, before, after: summarizeFills(node.fills) })
  }
}

return { mutatedNodeIds, skippedNodeIds, sample }
```

## Common Patterns: Renaming Layers

### Bulk Find-and-Replace in Names

```javascript
const nodes = figma.currentPage.findAll((n) => n.name.includes('Button'))

for (const node of nodes) {
  node.name = node.name.replace('Button', 'Btn')
}

return { mutatedNodeIds: nodes.map((node) => node.id) }
```

### Auto-Numbering Children

```javascript
const frame = await figma.getNodeByIdAsync('123:456')

if (!frame || !('children' in frame)) {
  throw new Error('Expected a node with children at 123:456')
}

for (let i = 0; i < frame.children.length; i++) {
  frame.children[i].name = `Item ${i + 1}`
}

return { mutatedNodeIds: frame.children.map((node) => node.id) }
```

### Content-Based Naming (Name from Text Content)

```javascript
const frames = figma.currentPage.findAllWithCriteria({ types: ['FRAME'] })

const mutatedNodeIds = []
for (const frame of frames) {
  // Use the type-indexed criteria for type-based searches; take the first match.
  const heading = frame.findAllWithCriteria({ types: ['TEXT'] })[0]
  if (heading) {
    frame.name = heading.characters.slice(0, 40)
    mutatedNodeIds.push(frame.id)
  }
}

return { mutatedNodeIds }
```

### Strip Auto-Generated Names

```javascript
const autoNamePattern = /^(Frame|Rectangle|Ellipse|Group|Vector|Line|Polygon|Star)\s+\d+$/
const nodes = figma.currentPage.findAll((n) => autoNamePattern.test(n.name))

for (const node of nodes) {
  node.name = node.type.toLowerCase()
}

return { mutatedNodeIds: nodes.map((node) => node.id) }
```

### Add Prefix with `/` Separator (Layer Panel Grouping)

Figma groups layers in the panel by `/` in names (e.g., `icons/arrow`, `icons/check`).

```javascript
// Use the type-indexed criteria for the type filter, then narrow by name.
const icons = figma.currentPage
  .findAllWithCriteria({ types: ['INSTANCE'] })
  .filter((n) => n.name.toLowerCase().includes('icon'))

const mutatedNodeIds = []
for (const icon of icons) {
  if (!icon.name.startsWith('icons/')) {
    icon.name = `icons/${icon.name}`
    mutatedNodeIds.push(icon.id)
  }
}

return { mutatedNodeIds }
```
