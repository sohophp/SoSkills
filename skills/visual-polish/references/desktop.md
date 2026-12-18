# Desktop

Map active window, owner, modal and tool palettes. Compare minimum supported width, snapped and maximized states. Drag between monitors with different scaling (e.g. 100% and 150%), reopen and check saved bounds after disconnect. Look for misplaced menus, blurred bitmaps and hit regions drifting from glyphs. Compare logical units to device pixels using the actual window scale.

On Windows inspect the framework's [DPI awareness](https://learn.microsoft.com/en-us/windows/win32/hidpi/high-dpi-desktop-application-development-on-windows) and existing relayout before adding manual scaling. Avoid double scaling. Follow native platform conventions elsewhere.

Trace Tab and reverse Tab, arrow navigation within groups, mnemonics, shortcut conflicts, default action, Escape and focus restoration to the invoking row. Preserve column resizing and selection in active and inactive windows. Test high contrast and larger text separately from DPI.
