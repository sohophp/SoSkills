# HTML email

Inspect final inlined HTML as well as the template. Preserve placeholders, tracking destinations, unsubscribe text and reading order. Keep the primary message, amount and action in live text. Give informative images meaningful alternatives, decorative ones empty alt, and reserve dimensions. Test blocked images without fetching remote assets.

Start with a fluid single column, explicit foreground/background pairs and an ordinary text link usable without images or head styles. Use presentation tables for fragile layout where needed, inline critical styles and add media queries as enhancements. Keep data tables semantic. Check narrow pane wrapping, long translated buttons, system fallback fonts, forced dark recoloring and transparent logos on both backgrounds.

Record each tested client, version, account type and mode separately. [Gmail CSS support](https://developers.google.com/workspace/gmail/design/css) varies by client and account. Compare classic Outlook for Windows separately from new Outlook, Apple Mail and Gmail as relevant. Browser previews and stripped-style simulations only expose risks. Never infer inbox support or send a test message from a preview request.

For automated Thunderbird tests use only a dedicated temporary profile with mail.provider.suppress_dialog_on_startup=true and launch with -headless -no-remote -new-instance -offline. Never touch the normal profile or process.
