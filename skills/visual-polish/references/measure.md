# Comparing a color change

From the installed skill directory run this read-only Python 3.9+ command. Quote hex values in the shell.

```sh
python3 scripts/contrast.py '#777777' '#FFFFFF' --after '#666666' '#FFFFFF'
```

Example review — web checkout, light theme, regular 16 CSS px helper text on solid white. The due date is harder to read than other required information. Friction. For the due-date component reuse the existing strong secondary text color if available. The proposed change from #777777 to #666666 gives about 4.48 → 5.74 against white. Inspect computed colors in both states after editing, and check dark theme separately. A computed proposal alone gives no evidence that the new style rendered.

Use [WCAG 2.2 contrast minimum](https://www.w3.org/TR/WCAG22/#contrast-minimum) for applicable web text at AA. Use 4.5 for regular text, --minimum 3 for qualifying large text (at least 18 pt regular or 14 pt bold, or equivalent for CJK). Check incidental, inactive and logotype exceptions. For [non-text contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast) use 3 for necessary visual information identifying active controls and states against adjacent colors, subject to exceptions. Use 7 for regular text when targeting enhanced AAA contrast. Outside the web label any borrowed thresholds as benchmarks.

The helper computes [relative luminance](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) for opaque six-digit sRGB only. The comparison uses full precision. A below-threshold result still exits successfully. Invalid arguments exit with code 2. No alpha, image sampling, CSS parsing or compliance verdict. If layers cannot be resolved, report the unknown background.
