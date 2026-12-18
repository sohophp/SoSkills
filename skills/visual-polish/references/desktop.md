# Desktop

Map active window, owner, modal and tool palettes. Compare minimum supported width, snapped and maximized states. Drag between monitors with different scaling (e.g. 100% and 150%), reopen and check saved bounds after disconnect. Look for misplaced menus, blurred bitmaps and hit regions drifting from glyphs. Compare logical units to device pixels using the actual window scale.

On Windows inspect the framework's [DPI awareness](https://learn.microsoft.com/en-us/windows/win32/hidpi/high-dpi-desktop-application-development-on-windows) and existing relayout before adding manual scaling. Avoid double scaling. Follow native platform conventions elsewhere.

Trace Tab and reverse Tab, arrow navigation within groups, mnemonics, shortcut conflicts, default action, Escape and focus restoration to the invoking row. Preserve column resizing and selection in active and inactive windows. Test high contrast and larger text separately from DPI.

## Windows exercise — select, filter, recover

Use a disposable list with two rows and a stubbed destructive command. At normal and higher DPI, resize to the minimum supported client area. Capture the full bounds of each action, intrinsic label and nearby hint against the client and each clipping parent. Verify pointer hit and painted text separately.

Select the second row, filter to one result, then none, then clear. Record counts, selected identity, disabled state, actual command dispatch and focus at each step. A stale enabled command on a hidden selection is a risk. Verify the product's intended selection policy on clearing. Open the confirmation using the keyboard. Compare warning visibility, emphasis, initial focus, default button, Enter command and Escape return. Test again with keyboard-only navigation. Offscreen control logs alone cannot establish screen-reader output or monitor switching.
