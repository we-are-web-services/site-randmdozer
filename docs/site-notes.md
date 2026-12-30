# R&M Dozer Service: site notes

- Client / domain: R&M Dozer Service, LLC (Colton Rains, Goliad TX) / randmdozer.com
- Started from template commit: waws-wp-site-template `8e71125` (copied 2026-12-29; the repo was created empty)
- Prototype link (works only while the repo is public): https://playground.wordpress.net/?blueprint-url=https://raw.githubusercontent.com/we-are-web-services/site-randmdozer/claude/site-setup/blueprint.json
  David chose 2026-12-29 to leave the repo public for now (an exception to the private-by-default rule). After the pull request merges, run `python3 scripts/make-blueprint.py main`.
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

## How the build is laid out (2026-12-29)

- `theme/rmd/`: block theme (header, footer, styles). No page builder.
- Contact form: **Ninja Forms** (David, 2026-12-29), built by `content/setup.php` from `content/contact-form.json`. It stores each submission, emails the site's admin address (change it in the form's Email action) and shows Thank You. It replaced our own form plugin.
- Plugins: the preview installs Ninja Forms and the standard list (`waws-hub/docs/standard-plugins.md`). Installed but off there: UpdraftPlus, WPS Hide Login, Postmark, Under Construction. In The Loop Companion is added at launch.
- `content/pages/*.html`: the ten pages as editor blocks, made by `content/build-pages.py` from `content/page-text.py`. Rerunning it overwrites hand edits.
- `content/setup.php`: creates the pages and settings (Playground and server).
- Media stays at the same `/wp-content/uploads/...` addresses; at launch copy `content/original/media/` into `uploads/`, then `wp media import --skip-copy` so it shows in the Media Library.

## Design match (2026-12-29, David: match the old site)

Theme and pages redone to measurements taken from the live site at 1440 and 390 pixels wide, then compared side by side over several passes. Tablet widths were not compared.
- Sections the old page code holds but does not show (extra blocks on Land Grading, Brush Clearing, Fence Line Clearing) were removed.
- Gallery shows the 107 photos the old page shows (`content/original/gallery-shown.json`). The other saved photos and the videos are not shown there, as on the old site.
- Still different on purpose: reviewer photos are letter circles (no copies of people's pictures), no reCAPTCHA box on Contact, no "protected" badge or tracking numbers.
- The old Pond page overlaps its numbered boxes on phones; the new one does not copy that.

## Changed from the old site

- Phone is 212-7252 everywhere, including the "Call For Free Estimate" buttons that linked to 208-7418.
- Reviews: the nine reviews are typed into Home and Services as a sliding row (the Trustindex widget is Blue Goat's). They no longer update themselves.
- Form: our own plugin instead of WPForms; a hidden trap field and a timing check instead of reCAPTCHA.
- "Land Clearing" card on Home and Services still links to Land Grading, as on the old site. Ask the client.
- The first gallery photo is a small, blurry logo (on the old site too). Ask before removing.

## Before launch

Checked against every Elementor feature on the old pages (2026-12-29): added the header that stays on screen, the tab icon, the share picture and the self-updating copyright year; fixed missing search titles and descriptions once Rank Math was installed. Trustindex's "Widgets for Google Reviews" is installed: connect Colton's Google listing and set up the widget under Trustindex.io in the dashboard, and it replaces the typed reviews by itself (not tried with a connected listing). Not matched: the fade-in of the phone menu panel is simpler.

From the old dashboard (read 2026-12-29):
- Done in the theme: business details for search engines on Home and Contact (with 212-7252; the old ones listed 208-7428) and the `/pads/` redirect.
- Form: the old one has the same five fields and four required, plus reCAPTCHA v2 (add keys in Ninja Forms) and a United States only filter. 7 entries to export before the old site goes.
- At launch: set who receives messages (the form's Email action; the old form sends to one Yahoo address) and set up Postmark.
- Not carried over: the lead tracking script (account 153663, looks like WhatConverts) and the Ads tag, until decided.

- **To do (David, 2026-12-29):** set up reCAPTCHA keys for the new site (the form has none now).
- **To decide (David, 2026-12-29):** possibly set up our own call tracking provider, to replace Blue Goat's WhatConverts.
- Paused until Blue Goat sends more (domain transfer, WordPress access, exports).

- Analytics `G-HK8ZTM46H1` (Colton's, David 2026-12-29) is in the theme and loads only on randmdozer.com. Ads tag `AW-17123287754` is not added until its owner is known.
- Install the standard plugins (`waws-hub/docs/standard-plugins.md`), including Rank Math (the pages already carry its title and description fields) and Postmark for form email.
- Test form email delivery on the server.
- Videos `Video.mov` and `Video_1.mov`: check they play on an iPhone and in Firefox; convert to mp4 if not.

## Plugins added beyond the standard list, and why

## Not seen or not done

- No dashboard login for the current site yet.
- Tested on a local WordPress 7.2 (SQLite), desktop and phone: all pages load, blocks open in the editor without errors, menu, gallery lightbox and form work.
- Playground link loads the home page with its images (checked 2026-12-29 about 8:50 AM Central, repo public).
- **Not tested:** real email delivery, videos playing, the map (blocked here), the server's PHP and database.
