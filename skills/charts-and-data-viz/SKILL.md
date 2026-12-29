---
name: charts-and-data-viz
description: Build charts with labelled axes, safe colours, readable legends and no misleading scales.
---

# Charts and Data Visualization

## Workflow

1. Start axes at zero for bars; label units and time range.
2. Colour series must pass colour-blind checks and differ by more than hue.
3. Tooltips show exact values; legends never overlap data.
4. Handle empty, single-point and huge-range data without breaking.
5. State source and freshness beside the chart.

6. Minimum chart label 11px at 320px width; patterns and gridlines must adapt to dark mode, never fixed white.

## Output

Show each chart with its data source, axis labels, scale choice and the values a reader should take away.

## Avoid

- Truncated axes that exaggerate small changes.
- Legends that force colour matching across the page.
