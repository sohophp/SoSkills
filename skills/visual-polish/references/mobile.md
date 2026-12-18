# Native mobile

Check small width, rotation, split view and keyboard open. Inspect top cutout, bottom gesture area, scroll end and sticky action insets. Apply each inset once. Verify the last field and recovery action remain reachable with the keyboard up.

Test [Apple Dynamic Type](https://developer.apple.com/design/human-interface-guidelines/typography) or Android font scale at default and a large accessibility setting. Prefer semantic text styles and flexible height. Stack label and value when a line cannot hold both. Recheck reading order and scroll position.

Measure the interactive bounds and adjacent overlaps independently of the visible glyph. [Android guidance](https://developer.android.com/guide/topics/ui/accessibility/apps#touch-targets) recommends at least 48 × 48 dp. Use target-platform guidance for other systems. Never compare raw screenshot pixels directly to dp or points. Exercise external keyboard or switch focus when supported.

## Exercise — change a reservation

In a sandbox open the date selector, rotate, choose an unavailable date, recover and review the price difference before confirming. Compare default and enlarged text as separate cases. Capture amount and button bounds inside the usable area above the keyboard. Count taps and re-entry. Verify the cost is readable before commitment, Back returns to the expected step and a retry does not duplicate the action. Record device and font scale. A simulated phone viewport alone cannot establish native behavior.
