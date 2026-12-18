# One order across four surfaces

Synthetic handoff example. All observations and targets below belong to this fictional product. Substitute local values, content, fonts and supported sizes. Targets remain proposals until tested.

## Extract the meaning

Compare the existing invoice detail, order list and message template using the same fixture (order A17, CNY 12,345.60, 待付款 / Awaiting payment, 查看订单 / View order). Trace each value to its data field, formatting function and style source. Check whether apparent drift is intentional with the nearest equivalent component.

- The invoice detail already shows currency and two decimals. The dense table drops the last zero. Bind both to the existing money formatter for this currency. Keep localized separators. Preserve the underlying amount and numeric sort.
- The list uses an amber dot alone while detail has a localized pending label. Reuse that label with the existing pending color as a secondary cue. Map paid and failed to their own labels. Never derive state from color.
- Detail and email already point to A17. Keep the existing View order destination and accessible name across variants. Opening details must never initiate payment.

These are semantic roles. Use existing theme names where available. Record exceptions next to the consuming component.

| Surface and baseline | Proposed local mapping | Repeatable verification |
| --- | --- | --- |
| Web summary at 320 CSS px, action right edge at 374 px | Keep summary value style, wrap the action below when it no longer fits. Use the existing primary button and focus treatment. | Measure document width ≤ 320 and visible button bounds. Tab both ways, check the ring against the actual background, open A17 in a local fixture. Repeat just above the wrap point. |
| Desktop list, 28 logical px rows, 20 visible, amount shows 12,345.6 | Keep compact rows, end-align tabular values and reuse the table's currency column header. Show pending text and keep the existing row command. | Compare visible count at the same window and scale, expect 20 at baseline. Verify .60, numeric sorting, selection and keyboard open after a DPI change. Let rows grow if text needs it. |
| Android at 320 dp width and doubled font scale, fixed 40 dp strip clips decimals | Stack label and value in a flexible block using system text styles. Keep the action reachable by scrolling with a 48 dp minimum hit height. | At default and enlarged font inspect the final digit, pending label and both hit dimensions. Open keyboard and scroll to the action above system bars. |
| Email, images off, zero readable action labels | Use live amount and status, one inline-styled View order link with the same href. | Block images and remove head styles separately and together. Count one readable link, compare href, inspect both themes. Record actual client results separately. |

Example decision log — prioritize the lost email action over the table's inconsistent precision when the amount is still correct. Escalate if a missing digit changes perceived cost. Record observed after-values only from a new run with the same fixture.
