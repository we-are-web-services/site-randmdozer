# Lessons (add to this as builds teach us things)

Reusable findings: blueprint tricks, plugins that misbehave in Playground, launch steps that were missed.
Existing sites do not pick up template changes automatically; note the template commit in each site's notes.

- 2026-10-17: the Playground blueprint is untested. The test tool (`@wp-playground/cli`) needs Node 24, and the cloud session has Node 22.
- 2026-10-17 (The Garage King): load a theme into Playground with one `writeFile` step per file, using `{"resource":"url","url":".../raw.githubusercontent.com/<repo>/<ref>/theme/<name>/<file>"}`, then `activateTheme`. `scripts/make-blueprint.py` in `site-thegarageking` generates this; copy it into the next site. The blueprint points at one branch (default `main`), so the link only works after merge and while the repo is public. Not yet proven in real Playground.
- 2026-10-17: Playground sites live under a path prefix, so root-relative links (`href="/slug"`) break there. The site theme's `functions.php` rewrites them through `home_url()` with a `render_block` filter; reuse it.
- 2026-10-17: the theme's own link colour (black) made footer links invisible on black. Set `color: inherit` for links inside dark sections.
- 2026-10-17: a local test works without Playground: WordPress zip plus the SQLite Database Integration plugin, `php -S`, wp-cli from the builds repo, then Chromium (Playwright) screenshots at 1440 and 390 px. Good enough to see the build; not a proof the blueprint works.
- 2026-10-17: Google Drive downloads of a PDF arrive as base64 in a tool-result file; decode it, render pages with `pdftoppm`, and view pairs of pages side by side to see the red/yellow/green comment colours (the text export drops them).
- 2026-10-17: UX Pilot share links are JavaScript apps. Fetching them gives nothing; render in headless Chromium and read the text from the page frame.
- 2026-10-18 (The Garage King): put behaviour (forms, lead storage, integrations) in a small plugin and keep the theme for looks, so a theme change never loses the form. Test with a real browser end to end: build the estimate, follow the button, fill the form, check the stored lead, and post to a throwaway local webhook.
- 2026-10-18: a form that says "Step 2" must lead to a real step 2. Capture the lead at step 1 so an abandoned booking is still a lead, and carry any calculator result into it. Read the client's lead steps from the questionnaire before building (page "Schedule Your Phone Quote" in the Garage King Website Content Outline & Questionnaire).
- 2026-10-18: show regular prices in a calculator and keep the buy-one-get-one offers as the reason to book, if that is how the client's funnel works. Ask before building discount rules.
- 2026-10-18: never put real prices in a repo that may go public; ship a pricing file with sample values and a visible "sample" note. **Superseded 2026-10-21:** prototypes now use the client's real prices and content (see rule 1 in `CLAUDE.md`); keep credentials and customer data out.
- 2026-10-18: do not use `pkill -f <name>` in a shell command that also contains that name; it kills the shell. Stop a local server by port instead.
- 2026-10-21 (Cowboy Co): a Shopify store's public `/products.json`, `/collections.json` and `/pages.json` can be read without a login and give the full product catalogue (titles, tags, vendors, prices, images). Use them to review a client's current store and to plan the WooCommerce import. Tags and vendors showed which hunts were the client's own and which were partners'.
- 2026-10-21: Claude cannot create the site repo (GitHub returns 404 creating a repo in the organization). David creates it with "Use this template".
