# Maintaining the website

1. Open the relevant `data/*.js` file. Preserve the JavaScript assignment and use strict JSON for its value.
2. Add or modify a record. Use real titles, dates, authors and URLs; omit unknown metadata rather than inventing it.
3. Run `python3 build_site.py` to regenerate the finished HTML.
4. Open the affected pages locally and check desktop and phone layouts. Commit the data and regenerated pages together.

## Publications

Add a record to `data/publications.js` using the example in `templates/new-publication.json`. Set `homepage` to `true` only for papers you want in the curated homepage list. The full list is grouped by year automatically and remains accessible even without JavaScript. `featured` remains in the original data for backwards compatibility; `homepage` controls homepage selection in the new version.

## Podcast

In `data/podcast.js`, update the `episodes` array. Fill `title`, `guest`, `description`, `date` and the Spotify URL when known. Only title and Spotify URL are required by the display, plus the episode number. If no image is available, set `image` and `imageAlt` to empty strings. For any new image, put it in `assets/images/`, record the exact dimensions in `data/image-dimensions.json`, and then rebuild.

## SSP report

Keep prior PDF paths intact for old links. Add a new PDF under `assets/docs/`, update `data/edukids.js` and the report cover image at `assets/images/edukids/ssp-report-cover.webp`. The annual table is calculated from the records in `annual`. Verify counts with the source report, avoiding double-counting across overlapping categories. The report summary text and period headings can be edited in `build_site.py` when a new reporting period replaces 2021–2026.

## Research and biography

Add research records with unique stable `slug` values and real images. Set `links` to relevant papers or code. Update `data/about-content.html` for career, training, awards and professional photographs. The common site header and footer live in `build_site.py`.

## Visual design

The typography uses Georgia for scholarly editorial headings and a native humanist sans-serif stack for readable body text. The cool neutral background (#F8F9F7), soft gray-green surface (#EDF1EE), ink (#202A2B) and teal (#244C52) keep attention on the content. Main text contrast is 13.93:1 on the page and 12.90:1 on the surface; muted text is 6.91:1 and 6.40:1, respectively. Teal links are 8.91:1 and 8.26:1; white text on teal is 9.41:1. There are no decorative gradients, cursor effects or scroll reveals. Native fonts deliberately avoid requiring font files or online font downloads.
