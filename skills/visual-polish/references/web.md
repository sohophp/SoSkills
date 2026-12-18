# Web

Drag through content breakpoints, checking either side of the first collision. Compare narrow, typical and wide widths. Inspect scroll width vs viewport, min-content, flex shrink, long URLs, sticky bars and dialogs. Let labels wrap before hiding actions. Isolate horizontal scrolling to inherently two-dimensional content. Verify keyboard traversal both ways, dialog return focus and visible indicators under fixed chrome. Inspect the focused rendering against its surroundings. A computed outline width alone misses transparent rings and clipping.

For [WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA web targets check text resize to 200% (1.4.4, exceptions include captions and images of text) and reflow at 320 CSS px wide for vertically scrolling content (1.4.10, e.g. 1280 at 400% zoom, except parts needing two dimensions). Check 2.4.7 and 2.4.11 for focus visibility and authored overlays entirely obscuring a focused component. Under 2.5.8 inspect actual targets against 24 × 24 CSS px and evaluate spacing, equivalent control, inline, user-agent and essential exceptions before flagging. These checks cover only part of AA.

## Exercise — edit a delivery address

At a narrow and a wide width, tab into Edit, submit a deliberately invalid local fixture and correct it. Record the focused element and visible field/error bounds under sticky headers, preserved values and count of repeated entries. Check the first and last actionable points against painted overlays. Close the dialog and verify return focus. Repeat at zoom and compare the same state before and after the patch. A smaller scroll width does not prove that labels survived.
