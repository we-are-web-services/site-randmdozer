# R&M Dozer Service: site notes

- Client / domain: R&M Dozer Service, LLC (Colton Rains, Goliad TX) / randmdozer.com
- Started from template commit: waws-wp-site-template `8e71125` (copied 2026-12-29; the repo was created empty)
- Prototype link and its repo visibility right now: none yet; private
- Records about the client, proposal and prices: `waws-hub/docs/rm-dozer-service.md` (not repeated here)

## What is being built (proposal of 2026-12-24)

- The ten live pages rebuilt in plain WordPress (simple theme, block editor, no Elementor or other page builder).
- Keep the same web addresses, titles, descriptions, wording, photos, videos, reviews and contact form.
- Built beside the live site; switched over only when the client approves.
- Target: ready for review before the end of December.

## The saved copy of the live site (2026-12-29, public pages and REST API only)

`content/original/`: `pages.json`, `media.json`, `html/` (10 pages), `media/` (368 files), `screenshots/` (desktop and phone).
The screenshots show a swapped-in tracking number; the page code holds the real one.
It is not a backup: no database, plugin settings, Yoast settings export, or form settings.

## Decisions and why

## Phone numbers and call tracking (found 2026-12-29)

- The live site runs **WhatConverts** call tracking (script `//s.ksrndkehqnwntyxlhgto.com/153663.js`, `$wc_leads`), presumably Blue Goat's. It replaces the number on screen (seen: 214-3235, 214-3189).
- The page code holds **(361) 212-7252**. The rebuild uses that number and does **not** copy the WhatConverts script.
- Ask the client: confirm 212-7252; and the second number, written 208-7428 on Home and Contact but linked as 208-7418 on service pages.

## Plugins added beyond the standard list, and why

## Not seen or not done

- No dashboard login for the current site yet.
- Theme and prototype not started.
