# Paul Adunola — academic website

A static personal website for GitHub Pages. The December 2026 refresh uses a restrained editorial layout, original research photographs, an accessible publication bibliography and simple typography. All six main pages and the 404 page are ordinary HTML; the only client-side JavaScript enhances publication search. There are no web frameworks, build services, trackers, external font requests or third-party dependencies required to display the site.

## Preview

Open `index.html` in a browser, or run `python3 -m http.server 8000` from the website directory and navigate to `http://localhost:8000/`. Use a local server to preview the custom 404 page correctly.

## Update content

Edit the records in `data/publications.js`, `data/research.js`, `data/latest.js`, `data/podcast.js`, `data/edukids.js`, or the biography fragment `data/about-content.html`. Data files use strict JSON syntax after the JavaScript assignment; use double quotes and no trailing commas. Then run:

```bash
python3 build_site.py
```

Python 3.9 or later is sufficient. Commit the edited data and all regenerated HTML pages, not only the data file. GitHub Pages serves those finished pages without running Python. `styles.css` controls the visual design; `script.js` controls the publication filters. For newly added photos, add their pixel width and height to `data/image-dimensions.json` so that `build_site.py` can include intrinsic sizes. Existing images and CV are preserved.

## Deploy to the existing repository

Use the `pauladunola-website-update.zip` overlay if updating the existing GitHub Pages repository. Extract its contents into the root of the local repository (overwrite the listed files but do not delete any unrelated files). The full ZIP is an independent previewable copy of the refreshed six-page site, based on the supplied original archive; it is **not** a mirror of every older file in the live repository. Keep the repository's legacy teaching pages, images, PDF CV and other unrelated files.

```bash
git clone https://github.com/pauladunola/pauladunola.github.io.git
cd pauladunola.github.io
# Extract the downloaded overlay into this directory, allowing overwrite.
unzip -o ~/Downloads/pauladunola-website-update.zip -d .
git status
git diff --stat
git add -A
git commit -m "Refresh academic website and update publications, podcast and SSP report"
git push origin main
```

If a clone already exists, use it instead and first bring it up to date. To review before deploying, create a branch (`git switch -c website-refresh`) and open a pull request instead of pushing to `main`.

## Source notes and verification

- The formerly accepted article by Suela et al. is now published: https://doi.org/10.1002/ppj2.70119.
- The formerly under-review article by Tavares Flores et al. is now published: https://doi.org/10.1002/tpg2.70317 (online 9 October 2026).
- The Casorzo et al. 2024 title was corrected using https://doi.org/10.1093/g3journal/jkae163.
- The existing publication list is retained, not claimed to be an exhaustive current bibliography. Google Scholar could not be fetched; all profile links are retained and the GitHub profile now matches the supplied URL.
- The supplied 2021–2026 SSP PDF is copied byte-for-byte. The impact page uses the counts on report pp. 4–7; category totals are not treated as distinct individuals and outreach counts are not added to them. The feeding figure (85) is reproduced as reported, even though the annual Category A counts for 2024–2026 sum to 74; verify this discrepancy with the foundation before interpreting it as a count of unique students.
- All three podcast URLs are supplied by Paul. Spotify did not return metadata, so episode order is based on the supplied order. The first episode title, guest and artwork come from the previous website, and the other two are labeled Episode 2 and Episode 3 until their titles and guest information are confirmed. Verify the mapping in Spotify before publication. The December date in recent updates denotes this website update, not an inferred launch date.
- The older 2025 report is retained at its original path for archival links. The new report is the featured download.
- Browser checks: all seven pages rendered in Chromium at widths of 1440 and 390 pixels with assets inlined for offline testing; no horizontal overflow, broken image assets or JavaScript errors. Search, year filter, clear and empty results were tested. Internal file references and anchors were checked. Actual GitHub Pages deployment and external Spotify playback were not tested because of connection permissions and external site access limits.
