---
name: charts-and-data-viz
description: Build charts with labelled axes, safe colours, readable legends and no misleading scales.
---

# Charts And Data Viz

Build charts with labelled axes, safe colours, readable legends and no misleading scales.

## Workflow

1. Start axes at zero for bars; label units and time range.
2. Colour series must pass colour-blind checks and differ by more than hue.
3. Tooltips show exact values; legends never overlap data.
4. Handle empty, single-point and huge-range data without breaking.
5. State source and freshness beside the chart.

6. Minimum chart label 11px at 320px width; patterns and gridlines must adapt to dark mode, never fixed white.

## Output

Report the result, checks run and remaining limits.

## Avoid

- Skipping the checks above.
